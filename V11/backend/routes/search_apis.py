from flask_restful import Resource, reqparse
from flask_security import auth_required, roles_accepted, current_user
from routes.models import Quiz, Subject, Questions, Chapter


class GlobalSearchAdminAPI(Resource):
    @auth_required('token')
    @roles_accepted('admin')
    def get(self):
        parser = reqparse.RequestParser()
        parser.add_argument('search', type=str, required=True, location='args')
        try:
            args = parser.parse_args()
            keyword = args['search']
            if not keyword or not keyword.strip():
                return {"message": "Search term cannot be empty."}, 400
            keyword = keyword.strip().lower()
        except Exception as e:
            return {"message": f"Invalid request: {str(e)}"}, 400

        quizzes_data = []
        for q in Quiz.query.filter(Quiz.qz_name.ilike(f"%{keyword}%")).all():
            chapter = Chapter.query.get(q.ch_id)
            subject = Subject.query.get(chapter.subject_id) if chapter else None
            quizzes_data.append({
                "qz_id": q.qz_id,
                "qz_name": q.qz_name,
                "date": q.date,
                "time_dur": q.time_dur,
                "subject": subject.sub_name if subject else None,
                "chapter": chapter.chap_name if chapter else None
            })

        subjects_data = [
            {"sub_id": s.sub_id, "sub_name": s.sub_name, "sub_about": s.sub_about}
            for s in Subject.query.filter(Subject.sub_name.ilike(f"%{keyword}%")).all()
        ]
        chapters_data = [
            {"chap_id": c.chap_id, "chap_name": c.chap_name, "chap_about": c.chap_about}
            for c in Chapter.query.filter(Chapter.chap_name.ilike(f"%{keyword}%")).all()
        ]
        questions_data = [
            {"ques_id": q.ques_id, "quiz_id": q.quiz_id, "ques_stat": q.ques_stat}
            for q in Questions.query.filter(Questions.ques_stat.ilike(f"%{keyword}%")).all()
        ]

        return {
            "quizzes": quizzes_data,
            "subjects": subjects_data,
            "chapters": chapters_data,
            "questions": questions_data
        }, 200



class GlobalSearchUserAPI(Resource):
    @auth_required('token')
    @roles_accepted('user')
    def get(self):
        parser = reqparse.RequestParser()
        parser.add_argument('search', type=str, required=True, location='args')
        try:
            args = parser.parse_args()
            keyword = args['search']
            if not keyword or not keyword.strip():
                return {"message": "Search term cannot be empty."}, 400
            keyword = keyword.strip().lower()
        except Exception as e:
            return {"message": f"Invalid request: {str(e)}"}, 400

        # Subjects
        subjects = Subject.query.filter(Subject.sub_name.ilike(f"%{keyword}%")).all()
        subjects_data = [
            {"sub_id": s.sub_id, "sub_name": s.sub_name, "sub_about": s.sub_about}
            for s in subjects
        ]

        # Chapters
        chapters = Chapter.query.filter(Chapter.chap_name.ilike(f"%{keyword}%")).all()
        chapters_data = [
            {"chap_id": c.chap_id, "chap_name": c.chap_name, "chap_about": c.chap_about}
            for c in chapters
        ]

        # Quizzes: match by quiz, subject, or chapter name
        quizzes = Quiz.query.join(Chapter, Quiz.ch_id == Chapter.chap_id)\
            .join(Subject, Chapter.subject_id == Subject.sub_id)\
            .filter(
                (Quiz.qz_name.ilike(f"%{keyword}%")) |
                (Chapter.chap_name.ilike(f"%{keyword}%")) |
                (Subject.sub_name.ilike(f"%{keyword}%"))
            ).all()
        quizzes_data = []
        for q in quizzes:
            chapter = Chapter.query.get(q.ch_id)
            subject = Subject.query.get(chapter.subject_id) if chapter else None
            num_questions = Questions.query.filter_by(quiz_id=q.qz_id).count()
            quizzes_data.append({
                "qz_id": q.qz_id,
                "qz_name": q.qz_name,
                "date": q.date,
                "time_dur": q.time_dur,
                "start_time": q.start_time.strftime("%Y-%m-%d %H:%M") if q.start_time else "",
                "end_time": q.end_time.strftime("%Y-%m-%d %H:%M") if q.end_time else "",
                "num_questions": num_questions,
                "subject": subject.sub_name if subject else None,
                "chapter": chapter.chap_name if chapter else None
            })

        return {
            "subjects": subjects_data,
            "chapters": chapters_data,
            "quizzes": quizzes_data
        }, 200