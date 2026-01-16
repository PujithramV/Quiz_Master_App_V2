from flask_restful import Resource
from flask import request, jsonify, make_response
from flask_security import utils, login_user, logout_user, auth_required, current_user

from user_datastore import user_datastore
from database import db



class UserProfile(Resource):
    @auth_required('token')
    def get(self):
        return {
            "id": current_user.id,
            "email": current_user.email,
            "full_name": current_user.full_name,
            "stream": current_user.stream,
            "DOB": current_user.DOB,
            "roles": [role.name for role in current_user.roles]
        }




# LOGIN API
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
        if not user or not utils.verify_password(password, user.password):
            return make_response(jsonify({'message': 'Invalid email or password.'}), 401)
        login_user(user)
        # Flask-Security provides get_auth_token() if token auth is enabled
        token = user.get_auth_token() if hasattr(user, 'get_auth_token') else None
        return make_response(jsonify({
            'message': 'Login successful.',
            'user': {
                'email': user.email,
                'roles': [role.name for role in user.roles],
                'auth_token': token
            }
        }), 200)

# LOGOUT API
class LogoutAPI(Resource):
    @auth_required('token')
    def post(self):
        logout_user()
        return make_response(jsonify({'message': 'Logout successful.'}), 200)

# REGISTER API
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

