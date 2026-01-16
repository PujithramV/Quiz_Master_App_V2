from flask_restful import Resource
from flask import request, jsonify, make_response
from flask_security import utils, login_user, logout_user, auth_required, current_user, roles_required

from datetime import datetime
from routes.user_datastore import user_datastore
from routes.database import db
from routes.models import db, User, Scores, User_Subject


class UserProfile(Resource):
    @auth_required('token')
    def get(self):
        return {
            "id": current_user.id,
            "email": current_user.email,
            "full_name": current_user.full_name,
            "stream": current_user.stream,
            "DOB": current_user.DOB,
            "roles": [role.name for role in current_user.roles],
            "password": "xxxxxxxx"
        }




# LOGIN
class LoginAPI(Resource):
    def post(self):
        data = request.get_json()
        if not data:
            return make_response(jsonify({'message': 'Missing credentials'}), 400)
        email = data.get('email')
        password = data.get('password')
        if not email or not password:
            return make_response(jsonify({'message': 'Email and password are required.'}), 400)

        user = user_datastore.find_user(email=email)
        if not user:
            # User does not exist
            return make_response(jsonify({'message': 'User not found'}), 401)
        if not utils.verify_password(password, user.password):
            # Password is incorrect
            return make_response(jsonify({'message': 'Invalid password'}), 401)

        login_user(user)
        token = user.get_auth_token() if hasattr(user, 'get_auth_token') else None
        return make_response(jsonify({
            'message': 'Login successful.',
            'user': {
                'email': user.email,
                'roles': [role.name for role in user.roles],
                'auth_token': token
            }
        }), 200)

# LOGOUT
class LogoutAPI(Resource):
    @auth_required('token')
    def post(self):
        logout_user()
        return make_response(jsonify({'message': 'Logout successful.'}), 200)

# REGISTER
class RegisterAPI(Resource):
    def post(self):
        data = request.get_json()
        if not data:
            return make_response(jsonify({'message': 'Missing registration data'}), 400)
        email = data.get('email')
        password = data.get('password')
        full_name = data.get('full_name')
        stream = data.get('stream')
        DOB = data.get('DOB')
        # Ensure all required fields are present
        if not all([email, password, full_name, stream, DOB]):
            return make_response(jsonify({'message': 'All fields are required.'}), 400)
        if user_datastore.find_user(email=email):
            return make_response(jsonify({'message': 'User already exists.'}), 409)
        # Assign 'user' role by default
        user_role = user_datastore.find_role('user')
        if not user_role:
            user_role = user_datastore.create_role(name='user', description='Regular user')
            db.session.commit()
        # Hash the password
        hashed_password = utils.hash_password(password)
        user_datastore.create_user(
            email=email,
            password=hashed_password,
            full_name=full_name,
            stream=stream,
            DOB=DOB,
            roles=[user_role]
        )
        db.session.commit()
        return make_response(jsonify({
            'message': 'Registration successful.',
            'user': {
                'email': email,
                'roles': [user_role.name]
            }
        }), 201)


#FORGOT PASS
class ForgotPasswordAPI(Resource):
    def post(self):
        data = request.get_json()
        email = data.get('email')
        new_password = data.get('password')
        if not email or not new_password:
            return {"message": "Email and new password are required."}, 400

        user = user_datastore.find_user(email=email)
        if not user or any(role.name == 'admin' for role in user.roles):
            return {"message": "No user found with this email."}, 404

        user.password = utils.hash_password(new_password)
        db.session.commit()
        return {"message": "Password has been reset successfully."}, 200






#CRUD Users --- Admin only
class UserListAPI(Resource):
    @roles_required('admin')
    def get(self):
        users = User.query.all()
        return [{
            "id": u.id,
            "email": u.email,
            "full_name": u.full_name,
            "stream": u.stream,
            "DOB": u.DOB,
            "roles": [role.name for role in u.roles]
        } for u in users], 200

    @roles_required('admin')
    def post(self):
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        full_name = data.get('full_name')
        stream = data.get('stream')
        DOB = data.get('DOB')
        if not all([email, password, full_name, stream, DOB]):
            return {"message": "All fields are required."}, 400
        if user_datastore.find_user(email=email):
            return {"message": "User already exists."}, 409
        user_role = user_datastore.find_role('user')
        hashed_password = utils.hash_password(password)
        user = user_datastore.create_user(
            email=email,
            password=hashed_password,
            full_name=full_name,
            stream=stream,
            DOB=DOB,
            roles=[user_role]
        )
        db.session.commit()
        return {"message": "User created.", "user_id": user.id}, 201

class UserDetailAPI(Resource):
    @roles_required('admin')
    def get(self, user_id):
        user = User.query.get(user_id)
        if not user:
            return {"message": "User not found."}, 404
        return {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "stream": user.stream,
            "DOB": user.DOB,
            "roles": [role.name for role in user.roles]
        }, 200

    @roles_required('admin')
    def put(self, user_id):
        user = User.query.get(user_id)
        if not user:
            return {"message": "User not found."}, 404
        data = request.get_json()
        # Email Update
        new_email = data.get('email')
        if new_email and new_email != user.email:
            # Checking if email already exists for another user
            if user_datastore.find_user(email=new_email):
                return {"message": "Email already in use by another user."}, 409
            user.email = new_email
        user.full_name = data.get('full_name', user.full_name)
        user.stream = data.get('stream', user.stream)
        user.DOB = data.get('DOB', user.DOB)
        # Only update password if provided
        new_password = data.get('password')
        if new_password:
            user.password = utils.hash_password(new_password)
        db.session.commit()
        return {"message": "User updated."}, 200

    @roles_required('admin')
    def delete(self, user_id):
        user = User.query.get(user_id)
        if not user:
            return {"message": "User not found."}, 404

        # Delete all scores
        Scores.query.filter_by(uu_id=user.id).delete()

        # Delete all user-subject
        User_Subject.query.filter_by(user_id=user.id).delete()

        # delete the user
        db.session.delete(user)
        db.session.commit()
        return {"message": "User and all related data deleted."}, 200
