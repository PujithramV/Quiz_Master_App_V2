from flask import Flask
from flask_restful import Api
from flask_security import Security
from datetime import datetime

from routes.config import Config
from routes.database import db
from routes.user_datastore import user_datastore

from routes.authentication_apis import UserProfile, LoginAPI, LogoutAPI, RegisterAPI, ForgotPasswordAPI
from routes.quiz_apis import SubjectList, SubjectDetail
from routes.quiz_apis import ChapterList, ChapterDetail
from routes.quiz_apis import QuizList, QuizDetail, QuizSubmissionAPI, QuizAvailabilityCheckAPI, AdminSummaryAPI, UserSummaryAPI
from routes.quiz_apis import QuestionsList, QuestionsDetail
from routes.quiz_apis import UserDashboardQuizList, UserScoresList, AdminQuizList
from routes.authentication_apis import UserListAPI, UserDetailAPI
from routes.search_apis import GlobalSearchAdminAPI, GlobalSearchUserAPI


from flask_cors import CORS







def create_app():
    app = Flask(__name__)
    CORS(app)  # Enables CORS for all routes and origins
    app.config.from_object(Config)
    db.init_app(app)
    api = Api(app, prefix="/api")

    # Redis Cache
    app.config.update({
        'CACHE_TYPE': 'RedisCache',
        'CACHE_REDIS_HOST': 'localhost',    # Redis server address
        'CACHE_REDIS_PORT': 6379,           # Redis port (default)
        'CACHE_REDIS_DB': 0,                # Redis DB (default)
        'CACHE_DEFAULT_TIMEOUT': 120        # Cache timeout in seconds
    })

    # Initialize cache
    from routes.cache import cache
    cache.init_app(app)

    # Flask-Security
    security = Security(app, user_datastore)

    # Register API resources
    api.add_resource(UserProfile, '/user_profile')
    api.add_resource(ForgotPasswordAPI, '/forgot_password')
    api.add_resource(UserListAPI, '/users')
    api.add_resource(UserDetailAPI, '/users/<int:user_id>')


    api.add_resource(LoginAPI, '/login')
    api.add_resource(LogoutAPI, '/logout')
    api.add_resource(RegisterAPI, '/register')
    
    api.add_resource(SubjectList, '/subjects')
    api.add_resource(SubjectDetail, '/subjects/<int:sub_id>')

    api.add_resource(ChapterList, '/chapters')
    api.add_resource(ChapterDetail, '/chapters/<int:chap_id>')

    api.add_resource(QuizList, '/quizzes')
    api.add_resource(QuizDetail, '/quizzes/<int:qz_id>')
    api.add_resource(QuizAvailabilityCheckAPI, '/quizzes/<int:quiz_id>/availability')
    api.add_resource(QuizSubmissionAPI, '/quizzes/<int:quiz_id>/submit')

    api.add_resource(QuestionsList, '/questions')
    api.add_resource(QuestionsDetail, '/questions/<int:ques_id>')

    api.add_resource(UserDashboardQuizList, '/user_dashboard_quizzes')
    api.add_resource(UserScoresList, '/user_scores')
    api.add_resource(AdminQuizList, '/admin/quizzes')

    api.add_resource(AdminSummaryAPI, '/admin_summary')
    api.add_resource(UserSummaryAPI, '/user_summary')
    
    api.add_resource(GlobalSearchAdminAPI, '/search_admin')
    api.add_resource(GlobalSearchUserAPI, '/search_user')





    #@app.route('/debug/admin', methods=["GET", "POST"])
    #def debug_admin():
    #    admin = user_datastore.find_user(email='admin@gmail.com')
    #    return {"exists": admin is not None}



    # ---- ONLY DO THIS ONCE ----
    with app.app_context():
        db.create_all()
        # Create admin role if it doesn't exist
        if not user_datastore.find_role('admin'):
            user_datastore.create_role(name='admin', description='Administrator')
        
        # Create admin user if it doesn't exist
        admin_email = 'admin@gmail.com'
        admin_password = '123456789'
        admin_user = user_datastore.find_user(email=admin_email)
        if not admin_user:
            user_datastore.create_user(
                email=admin_email,
                password=admin_password,
                roles=['admin'],
                full_name='Administrator',
                stream='admin',
                DOB='01-01-1111'
            )
        db.session.commit()
    # ---- END FIX ----

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)