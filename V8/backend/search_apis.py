from flask_restful import Resource
from flask import request
from flask_security import auth_required
from models import Subject, Chapter, Quiz, Questions

class GlobalSearchAPI(Resource):
    @auth_required('token')
    def get(self):
        q = request.args.get('q', '').strip()
        if not q:
            return {"message": "No search term provided."}, 400

        # Case-insensitive partial search
        like_pattern = f"%{q}%"

        # Search Subjects
        subjects = Subject.query.filter(
            (Subject.sub_name.ilike(like_pattern)) |
            (Subject.sub_about.ilike(like_pattern))
        ).all()

        # Search Chapters
        chapters = Chapter.query.filter(
            (Chapter.chap_name.ilike(like_pattern)) |
            (Chapter.chap_about.ilike(like_pattern))
        ).all()

        # Search Quizzes
        quizzes = Quiz.query.filter(
            Quiz.qz_name.ilike(like_pattern)
        ).all()

        # Search Questions (statement and options)
        questions = Questions.query.filter(
            (Questions.ques_stat.ilike(like_pattern)) |
            (Questions.opt_1.ilike(like_pattern)) |
            (Questions.opt_2.ilike(like_pattern)) |
            (Questions.opt_3.ilike(like_pattern)) |
            (Questions.opt_4.ilike(like_pattern))
        ).all()

        return {
            "subjects": [
                {"sub_id": s.sub_id, "sub_name": s.sub_name, "sub_about": s.sub_about}
                for s in subjects
            ],
            "chapters": [
                {"chap_id": c.chap_id, "chap_name": c.chap_name, "chap_about": c.chap_about, "subject_id": c.subject_id}
                for c in chapters
            ],
            "quizzes": [
                {"qz_id": qz.qz_id, "qz_name": qz.qz_name, "date": qz.date, "time": qz.time, "time_dur": qz.time_dur}
                for qz in quizzes
            ],
            "questions": [
                {
                    "ques_id": qn.ques_id,
                    "quiz_id": qn.quiz_id,
                    "ques_stat": qn.ques_stat,
                    "opt_1": qn.opt_1,
                    "opt_2": qn.opt_2,
                    "opt_3": qn.opt_3,
                    "opt_4": qn.opt_4
                }
                for qn in questions
            ]
        }, 200
