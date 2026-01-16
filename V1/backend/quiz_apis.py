from flask_restful import Resource, reqparse
from flask_security import roles_required, auth_required
from models import db, Subject

subject_parser = reqparse.RequestParser()
subject_parser.add_argument('name', type=str, required=True)

class SubjectList(Resource):
    @auth_required('token')
    def get(self):
        subjects = Subject.query.all()
        return [{"id": s.id, "name": s.name} for s in subjects]

    @roles_required('admin')
    def post(self):
        args = subject_parser.parse_args()
        subject = Subject(name=args['name'])
        db.session.add(subject)
        db.session.commit()
        return {"id": subject.id, "name": subject.name}, 201
