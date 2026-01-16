from flask_restful import Resource
from flask import request
from datetime import datetime
from flask_security import roles_required, auth_required
from routes.models import db, Subject, Chapter, Quiz, Questions, Scores, User

from routes.cache import cache


# Subject Classes
class SubjectList(Resource):
    @auth_required('token')
    @cache.cached(timeout=60, key_prefix="subject_list")
    def get(self):
        subjects = Subject.query.all()
        return [
            {
                "sub_id": s.sub_id,
                "sub_name": s.sub_name,
                "sub_about": s.sub_about
            } for s in subjects
        ], 200

    @roles_required('admin')
    def post(self):
        data = request.get_json()
        sub_name = data.get('sub_name')
        sub_about = data.get('sub_about')
        if not sub_name or not sub_about:
            return {"message": "sub_name and sub_about are required."}, 400

        existing_subject = Subject.query.filter_by(sub_name=sub_name, sub_about=sub_about).first()
        existing_sub_only = Subject.query.filter_by(sub_name=sub_name).first()

        if existing_sub_only:
            if existing_subject:
                return {"message": "Subject with this NAME and DESC already exists."}, 409
            return {"message": "Subject with this NAME already exists"}, 409

        subject = Subject(sub_name=sub_name, sub_about=sub_about)
        db.session.add(subject)
        db.session.commit()
        return {
            "message": "Subject created",
            "subject": {
                "sub_id": subject.sub_id,
                "sub_name": subject.sub_name,
                "sub_about": subject.sub_about
            }
        }, 201

class SubjectDetail(Resource):
    @auth_required('token')
    def get(self, sub_id):
        subject = Subject.query.get(sub_id)
        if not subject:
            return {"message": "Subject not found"}, 404
        return {
            "sub_id": subject.sub_id,
            "sub_name": subject.sub_name,
            "sub_about": subject.sub_about
        }, 200

    @roles_required('admin')
    def put(self, sub_id):
        subject = Subject.query.get(sub_id)
        if not subject:
            return {"message": "Subject not found"}, 404
        data = request.get_json()
        sub_name = data.get('sub_name')
        sub_about = data.get('sub_about')
        if not sub_name or not sub_about:
            return {"message": "sub_name and sub_about are required."}, 400
        subject.sub_name = sub_name
        subject.sub_about = sub_about
        db.session.commit()
        return {
            "message": "Subject updated",
            "subject": {
                "sub_id": subject.sub_id,
                "sub_name": subject.sub_name,
                "sub_about": subject.sub_about
            }
        }, 200

    @roles_required('admin')
    def delete(self, sub_id):
        subject = Subject.query.get(sub_id)
        if not subject:
            return {"message": "Subject not found"}, 404

        # Delete all chapters
        chapters = Chapter.query.filter_by(subject_id=sub_id).all()
        for chapter in chapters:
            # Delete all quizzes
            quizzes = Quiz.query.filter_by(ch_id=chapter.chap_id).all()
            for quiz in quizzes:
                # Delete all questions
                Questions.query.filter_by(quiz_id=quiz.qz_id).delete()
                # Delete all scores
                Scores.query.filter_by(quiz_id=quiz.qz_id).delete()
                db.session.delete(quiz)
            db.session.delete(chapter)

        db.session.delete(subject)
        db.session.commit()
        return {"message": "Subject and all related data deleted"}, 200












# Chapter Classes
class ChapterList(Resource):
    @auth_required('token')
    @cache.cached(timeout=90, key_prefix="chapter_list")
    def get(self):
        chapters = Chapter.query.all()
        return [
            {
                "chap_id": c.chap_id,
                "chap_name": c.chap_name,
                "chap_about": c.chap_about,
                "subject_id": c.subject_id
            } for c in chapters
        ], 200

    @roles_required('admin')
    def post(self):
        data = request.get_json()
        chap_name = data.get('chap_name')
        chap_about = data.get('chap_about')
        subject_id = data.get('subject_id')
        if not all([chap_name, chap_about, subject_id]):
            return {"message": "chap_name, chap_about, and subject_id are required."}, 400

        existing_chap = Chapter.query.filter_by(chap_name=chap_name, subject_id=subject_id).first()
        existing_chap_only = Chapter.query.filter_by(chap_name=chap_name).first()

        if existing_chap_only:
            if existing_chap:
                return {"message": "Chapter with this NAME & DESC already exists."}, 409
            return {"message": "Chapter with this NAME already exists."}, 409

        chapter = Chapter(chap_name=chap_name, chap_about=chap_about, subject_id=subject_id)
        db.session.add(chapter)
        db.session.commit()
        return {
            "message": "Chapter created",
            "chapter": {
                "chap_id": chapter.chap_id,
                "chap_name": chapter.chap_name,
                "chap_about": chapter.chap_about,
                "subject_id": chapter.subject_id
            }
        }, 201

class ChapterDetail(Resource):
    @auth_required('token')
    def get(self, chap_id):
        chapter = Chapter.query.get(chap_id)
        if not chapter:
            return {"message": "Chapter not found"}, 404
        return {
            "chap_id": chapter.chap_id,
            "chap_name": chapter.chap_name,
            "chap_about": chapter.chap_about,
            "subject_id": chapter.subject_id
        }, 200

    @roles_required('admin')
    def put(self, chap_id):
        chapter = Chapter.query.get(chap_id)
        if not chapter:
            return {"message": "Chapter not found"}, 404
        data = request.get_json()
        chap_name = data.get('chap_name')
        chap_about = data.get('chap_about')
        subject_id = data.get('subject_id')
        if not all([chap_name, chap_about, subject_id]):
            return {"message": "chap_name, chap_about, and subject_id are required."}, 400

        existing_chap = Chapter.query.filter_by(chap_name=chap_name, subject_id=subject_id).first()
        if existing_chap and existing_chap.chap_id != chap_id:
            return {"message": "Chapter with this name already exists for this subject."}, 409

        chapter.chap_name = chap_name
        chapter.chap_about = chap_about
        chapter.subject_id = subject_id
        db.session.commit()
        return {
            "message": "Chapter updated",
            "chapter": {
                "chap_id": chapter.chap_id,
                "chap_name": chapter.chap_name,
                "chap_about": chapter.chap_about,
                "subject_id": chapter.subject_id
            }
        }, 200

    @roles_required('admin')
    def delete(self, chap_id):
        chapter = Chapter.query.get(chap_id)
        if not chapter:
            return {"message": "Chapter not found"}, 404

        # Delete all quizzes
        quizzes = Quiz.query.filter_by(ch_id=chap_id).all()
        for quiz in quizzes:
            # Delete all questions
            Questions.query.filter_by(quiz_id=quiz.qz_id).delete()
            # Delete all scores
            Scores.query.filter_by(quiz_id=quiz.qz_id).delete()
            db.session.delete(quiz)

        db.session.delete(chapter)
        db.session.commit()
        return {"message": "Chapter and all related data deleted"}, 200













#Quizzes Class
class QuizList(Resource):
    @auth_required('token')
    @cache.cached(timeout=90, key_prefix="quiz_list")
    def get(self):
        quizzes = Quiz.query.all()
        result = []
        for q in quizzes:
            chapter = Chapter.query.get(q.ch_id)
            subject = Subject.query.get(chapter.subject_id) if chapter else None
            num_questions = Questions.query.filter_by(quiz_id=q.qz_id).count()
            result.append({
                "qz_id": q.qz_id,
                "qz_name": q.qz_name,
                "num_questions": num_questions,
                "subject": subject.sub_name if subject else None,
                "chapter": chapter.chap_name if chapter else None,
                "date": q.date,
                "time_dur": q.time_dur,
                "ch_id": q.ch_id,
                "start_time": q.start_time.isoformat() if q.start_time else None,
                "end_time": q.end_time.isoformat() if q.end_time else None
            })
        return result, 200

    @roles_required('admin')
    def post(self):
        data = request.get_json()
        qz_name = data.get('qz_name')
        date = data.get('date')
        start_time_str = data.get('start_time')
        end_time_str = data.get('end_time')
        time_dur = data.get('time_dur')
        ch_id = data.get('ch_id')

        # Check for missing fields
        if not all([qz_name, date, start_time_str, end_time_str, time_dur, ch_id]):
            return {"message": "qz_name, date, start_time, end_time, time_dur, and ch_id are required."}, 400

        # Parse start and end times
        try:
            start_time = datetime.fromisoformat(start_time_str)
            end_time = datetime.fromisoformat(end_time_str)
        except Exception:
            return {"message": "Invalid date format for start_time or end_time. Use ISO format."}, 400

        # Prevent duplicate quiz name under the same chapter
        existing_quiz = Quiz.query.filter_by(qz_name=qz_name, ch_id=ch_id).first()
        existing_quiz_only = Quiz.query.filter_by(qz_name=qz_name).first()
        if existing_quiz_only:
            if existing_quiz:
                return {"message": "Quiz with this NAME & Desc."}, 409
            return {"message": "Quiz with this NAME exists."}, 409

        quiz = Quiz(
            qz_name=qz_name, date=date, time_dur=time_dur, ch_id=ch_id,
            start_time=start_time, end_time=end_time
        )
        db.session.add(quiz)
        db.session.commit()
        return {
            "message": "Quiz created",
            "quiz": {
                "qz_id": quiz.qz_id,
                "qz_name": quiz.qz_name,
                "date": quiz.date,
                "time_dur": quiz.time_dur,
                "ch_id": quiz.ch_id,
                "start_time": quiz.start_time.isoformat() if quiz.start_time else None,
                "end_time": quiz.end_time.isoformat() if quiz.end_time else None
            }
        }, 201


class QuizDetail(Resource):
    @auth_required('token')
    def get(self, qz_id):
        quiz = Quiz.query.get(qz_id)
        if not quiz:
            return {"message": "Quiz not found"}, 404
        return {
            "qz_id": quiz.qz_id,
            "qz_name": quiz.qz_name,
            "date": quiz.date,
            "time_dur": quiz.time_dur,
            "ch_id": quiz.ch_id,
            "start_time": quiz.start_time.isoformat() if quiz.start_time else None,
            "end_time": quiz.end_time.isoformat() if quiz.end_time else None
        }, 200

    @roles_required('admin')
    def put(self, qz_id):
        quiz = Quiz.query.get(qz_id)
        if not quiz:
            return {"message": "Quiz not found"}, 404

        data = request.get_json()
        qz_name = data.get('qz_name')
        date = data.get('date')
        start_time_str = data.get('start_time')
        end_time_str = data.get('end_time')
        time_dur = data.get('time_dur')
        ch_id = data.get('ch_id')

        if not all([qz_name, date, start_time_str, end_time_str, time_dur, ch_id]):
            return {"message": "qz_name, date, start_time, end_time, time_dur, and ch_id are required."}, 400

        try:
            start_time = datetime.fromisoformat(start_time_str)
            end_time = datetime.fromisoformat(end_time_str)
        except Exception:
            return {"message": "Invalid date format for start_time or end_time. Use ISO format."}, 400

        # Prevent duplicate on update
        existing_quiz = Quiz.query.filter_by(qz_name=qz_name, ch_id=ch_id).first()
        if existing_quiz and existing_quiz.qz_id != qz_id:
            return {"message": "Quiz with this name already exists for this chapter."}, 409

        quiz.qz_name = qz_name
        quiz.date = date
        quiz.time_dur = time_dur
        quiz.ch_id = ch_id
        quiz.start_time = start_time
        quiz.end_time = end_time

        db.session.commit()
        return {
            "message": "Quiz updated",
            "quiz": {
                "qz_id": quiz.qz_id,
                "qz_name": quiz.qz_name,
                "date": quiz.date,
                "time_dur": quiz.time_dur,
                "ch_id": quiz.ch_id,
                "start_time": quiz.start_time.isoformat() if quiz.start_time else None,
                "end_time": quiz.end_time.isoformat() if quiz.end_time else None
            }
        }, 200


    @roles_required('admin')
    @roles_required('admin')
    def delete(self, qz_id):
        quiz = Quiz.query.get(qz_id)
        if not quiz:
            return {"message": "Quiz not found"}, 404

        # Delete all questions in this quiz
        Questions.query.filter_by(quiz_id=qz_id).delete()
        # Delete all scores for this quiz
        Scores.query.filter_by(quiz_id=qz_id).delete()

        db.session.delete(quiz)
        db.session.commit()
        return {"message": "Quiz and all related data deleted"}, 200







class QuizAvailabilityCheckAPI(Resource):
    @auth_required('token')
    def get(self, quiz_id):
        quiz = Quiz.query.get(quiz_id)
        if not quiz:
            return {"message": "Quiz not found"}, 404
        now = datetime.utcnow()
        if now < quiz.start_time:
            return {"message": "Quiz has Not Started"}, 403
        if now > quiz.end_time:
            return {"message": "Quiz has Expired"}, 403
        return {"message": "Quiz is Available"}, 200














#Questions Class
from flask_security import current_user

class QuestionsList(Resource):
    @auth_required('token')
    @cache.cached(timeout=90, key_prefix=lambda: f"questions_list_{request.args.get('quiz_id', '')}")
    def get(self):
        quiz_id = request.args.get('quiz_id')
        query = Questions.query
        if quiz_id:
            query = query.filter_by(quiz_id=quiz_id)
        questions = query.all()

        result = []
        for q in questions:
            question_data = {
                "ques_id": q.ques_id,
                "quiz_id": q.quiz_id,
                "ques_stat": q.ques_stat,
                "opt_1": q.opt_1,
                "opt_2": q.opt_2,
                "opt_3": q.opt_3,
                "opt_4": q.opt_4,
                "opt_c": q.opt_c  # Always include for now
            }
            # Only include opt_c if current user is admin
            if 'admin' in [role.name for role in current_user.roles]:
                question_data["opt_c"] = q.opt_c
            result.append(question_data)
        return result, 200

    @roles_required('admin')
    def post(self):
        data = request.get_json()
        quiz_id = data.get('quiz_id')
        ques_stat = data.get('ques_stat')
        opt_1 = data.get('opt_1')
        opt_2 = data.get('opt_2')
        opt_3 = data.get('opt_3')
        opt_4 = data.get('opt_4')
        opt_c = data.get('opt_c')
        if not all([quiz_id, ques_stat, opt_1, opt_2, opt_3, opt_4, opt_c]):
            return {"message": "All question fields are required."}, 400

        # Prevent duplicate question in same quiz
        existing_question = Questions.query.filter_by(quiz_id=quiz_id, ques_stat=ques_stat).first()
        if existing_question:
            return {"message": "Question already exists in this quiz."}, 409

        question = Questions(
            quiz_id=quiz_id,
            ques_stat=ques_stat,
            opt_1=opt_1,
            opt_2=opt_2,
            opt_3=opt_3,
            opt_4=opt_4,
            opt_c=opt_c
        )
        db.session.add(question)
        db.session.commit()
        return {
            "message": "Question created",
            "question": {
                "ques_id": question.ques_id,
                "quiz_id": question.quiz_id,
                "ques_stat": question.ques_stat,
                "opt_1": question.opt_1,
                "opt_2": question.opt_2,
                "opt_3": question.opt_3,
                "opt_4": question.opt_4,
                "opt_c": question.opt_c
            }
        }, 201

class QuestionsDetail(Resource):
    @auth_required('token')
    def get(self, ques_id):
        question = Questions.query.get(ques_id)
        if not question:
            return {"message": "Question not found"}, 404
        # Do NOT return opt_c to users attempting the quiz!
        return {
            "ques_id": question.ques_id,
            "quiz_id": question.quiz_id,
            "ques_stat": question.ques_stat,
            "opt_1": question.opt_1,
            "opt_2": question.opt_2,
            "opt_3": question.opt_3,
            "opt_4": question.opt_4,
            "opt_c": question.opt_c

        }, 200

    @roles_required('admin')
    def put(self, ques_id):
        question = Questions.query.get(ques_id)
        if not question:
            return {"message": "Question not found"}, 404
        data = request.get_json()
        ques_stat = data.get('ques_stat')
        opt_1 = data.get('opt_1')
        opt_2 = data.get('opt_2')
        opt_3 = data.get('opt_3')
        opt_4 = data.get('opt_4')
        opt_c = data.get('opt_c')
        if not all([ques_stat, opt_1, opt_2, opt_3, opt_4, opt_c]):
            return {"message": "All question fields are required."}, 400

        question.ques_stat = ques_stat
        question.opt_1 = opt_1
        question.opt_2 = opt_2
        question.opt_3 = opt_3
        question.opt_4 = opt_4
        question.opt_c = opt_c
        db.session.commit()
        return {
            "message": "Question updated",
            "question": {
                "ques_id": question.ques_id,
                "quiz_id": question.quiz_id,
                "ques_stat": question.ques_stat,
                "opt_1": question.opt_1,
                "opt_2": question.opt_2,
                "opt_3": question.opt_3,
                "opt_4": question.opt_4,
                "opt_c": question.opt_c
            }
        }, 200

    @roles_required('admin')
    def delete(self, ques_id):
        question = Questions.query.get(ques_id)
        if not question:
            return {"message": "Question not found"}, 404

        db.session.delete(question)
        db.session.commit()
        return {"message": "Question deleted"}, 200














#qUIZ start API? --- DONE


#Quiz Evaluation & Score
class QuizSubmissionAPI(Resource):
    @auth_required('token')
    def post(self, quiz_id):
        """
        Expects JSON:
        {
            "answers": [
                {"ques_id": 1, "selected": "4"},
                {"ques_id": 2, "selected": "Paris"},
                ...
            ],
            "time_atmpt": "2025-07-05 10:30"
        }
        """
        # Only allow users (not admins) to submit quizzes
        user_roles = [role.name for role in current_user.roles]
        if 'user' not in user_roles:
            return {"message": "Only users can attempt and submit quizzes."}, 403

        data = request.get_json()
        answers = data.get('answers', [])
        attempt_time = datetime.utcnow()

        # Fetch all questions for this quiz
        quiz_questions = {q.ques_id: q for q in Questions.query.filter_by(quiz_id=quiz_id).all()}
        score = 0

        for ans in answers:
            ques_id = ans.get('ques_id')
            selected = ans.get('selected')
            question = quiz_questions.get(ques_id)
            if question and selected == question.opt_c:
                score += 1

        # Save/update the user's score for this quiz
        existing_score = Scores.query.filter_by(quiz_id=quiz_id, uu_id=current_user.id).first()
        if existing_score:
            existing_score.total_sc = score
            existing_score.time_atmpt = attempt_time
        else:
            new_score = Scores(
                quiz_id=quiz_id,
                uu_id=current_user.id,
                time_atmpt=attempt_time,
                total_sc=score
            )
            db.session.add(new_score)
        db.session.commit()

        return {
            "message": "Quiz submitted",
            "score": score,
            "total_questions": len(quiz_questions)
        }, 200















#Admin Quizzes List
class AdminQuizList(Resource):
    @roles_required('admin')
    @cache.cached(timeout=90, key_prefix="admin_quiz_list")
    def get(self):
        quizzes = Quiz.query.all()
        result = []
        for q in quizzes:
            chapter = Chapter.query.get(q.ch_id)
            subject = Subject.query.get(chapter.subject_id) if chapter else None
            num_questions = Questions.query.filter_by(quiz_id=q.qz_id).count()
            result.append({
                "qz_id": q.qz_id,
                "qz_name": q.qz_name,
                "chapter": chapter.chap_name if chapter else None,
                "subject": subject.sub_name if subject else None,
                "date": q.date,
                "time": q.time,
                "time_dur": q.time_dur,
                "num_questions": num_questions
            })
        return result, 200














#User Dashboard
class UserDashboardQuizList(Resource):
    @auth_required('token')
    @cache.cached(timeout=60, key_prefix=lambda: f"user_dashboard_{current_user.id}")

    def get(self):
        now = datetime.utcnow()
        # Get all quiz IDs the user has attempted
        attempted_quiz_ids = [score.quiz_id for score in Scores.query.filter_by(uu_id=current_user.id).all()]
        # Get quizzes NOT attempted and only for user's subjects
        quizzes = Quiz.query.join(Chapter, Quiz.ch_id == Chapter.chap_id)\
            .filter(
                ~Quiz.qz_id.in_(attempted_quiz_ids),
                Quiz.end_time > now
            ).all()
        result = []
        for q in quizzes:
            chapter = Chapter.query.get(q.ch_id)
            subject = Subject.query.get(chapter.subject_id) if chapter else None
            num_questions = Questions.query.filter_by(quiz_id=q.qz_id).count()
            result.append({
                "qz_id": q.qz_id,
                "qz_name": q.qz_name,
                "num_questions": num_questions,
                "subject": subject.sub_name if subject else None,
                "chapter": chapter.chap_name if chapter else None,
                "date": q.date,
                "start_time": q.start_time.isoformat() if q.start_time else None,
                "end_time": q.end_time.isoformat() if q.end_time else None,
                "time_dur": q.time_dur
            })
        return result, 200












#Scores TAB
class UserScoresList(Resource):
    @auth_required('token')
    @cache.cached(timeout=60, key_prefix=lambda: f"user_scores_{current_user.id}")
    def get(self):
        now = datetime.utcnow()
        attempted_scores = Scores.query.filter_by(uu_id=current_user.id).all()
        attempted_quiz_ids = set(score.quiz_id for score in attempted_scores)
        expired_quizzes = Quiz.query.filter(Quiz.end_time <= now).all()
        expired_quiz_ids = set(q.qz_id for q in expired_quizzes)
        unattempted_expired_quiz_ids = expired_quiz_ids - attempted_quiz_ids
        results = []
        # Attempted quizzes
        for score in attempted_scores:
            quiz = Quiz.query.get(score.quiz_id)
            if not quiz:
                continue
            chapter = Chapter.query.get(quiz.ch_id)
            subject = Subject.query.get(chapter.subject_id) if chapter else None
            num_questions = Questions.query.filter_by(quiz_id=quiz.qz_id).count()
            results.append({
                "qz_id": quiz.qz_id,
                "qz_name": quiz.qz_name,
                "num_questions": num_questions,
                "subject": subject.sub_name if subject else None,
                "chapter": chapter.chap_name if chapter else None,
                "date": quiz.date,
                "start_time": quiz.start_time.isoformat() if quiz.start_time else None,
                "end_time": quiz.end_time.isoformat() if quiz.end_time else None,
                "time_dur": quiz.time_dur,
                "final_score": score.total_sc
            })
        # Missed quizzes (expired, unattempted)
        for qid in unattempted_expired_quiz_ids:
            quiz = Quiz.query.get(qid)
            if not quiz:
                continue
            chapter = Chapter.query.get(quiz.ch_id)
            subject = Subject.query.get(chapter.subject_id) if chapter else None
            num_questions = Questions.query.filter_by(quiz_id=qid).count()
            results.append({
                "qz_id": quiz.qz_id,
                "qz_name": quiz.qz_name,
                "num_questions": num_questions,
                "subject": subject.sub_name if subject else None,
                "chapter": chapter.chap_name if chapter else None,
                "date": quiz.date,
                "start_time": quiz.start_time.isoformat() if quiz.start_time else None,
                "end_time": quiz.end_time.isoformat() if quiz.end_time else None,
                "time_dur": quiz.time_dur,
                "final_score": None  # Mark as missed
            })
        return results, 200










#Admin Summary
class AdminSummaryAPI(Resource):
    @auth_required('token')
    @roles_required('admin')
    @cache.cached(timeout=120, key_prefix="admin_summary")
    def get(self):
        # Total users
        total_users = User.query.count()
        # Total quizzes
        total_quizzes = Quiz.query.count()
        # Total questions
        total_questions = Questions.query.count()
        # Total attempts (submitted scores)
        total_attempts = Scores.query.count()

        # Average score per quiz
        quiz_scores = []
        quizzes = Quiz.query.all()
        for quiz in quizzes:
            scores = Scores.query.filter_by(quiz_id=quiz.qz_id).all()
            num_questions = Questions.query.filter_by(quiz_id=quiz.qz_id).count()
            avg_score = (
                round(sum(s.total_sc for s in scores) / len(scores), 2) if scores else 0
            )
            quiz_scores.append({
                "quiz_name": quiz.qz_name,
                "avg_score": avg_score,
                "total_questions": num_questions,
                "attempts": len(scores)
            })

        return {
            "total_users": total_users,
            "total_quizzes": total_quizzes,
            "total_questions": total_questions,
            "total_attempts": total_attempts,
            "quiz_scores": quiz_scores
        }, 200





#User Summary
class UserSummaryAPI(Resource):
    @auth_required('token')
    @cache.cached(timeout=60, key_prefix=lambda: f"user_summary_{current_user.id}")
    def get(self):
        # Total quizzes attempted by the user
        scores = Scores.query.filter_by(uu_id=current_user.id).all()
        total_attempted = len(scores)
        # Total quizzes available (for user)
        total_quizzes = Quiz.query.count()
        # Total correct answers and total questions attempted
        total_correct = sum(s.total_sc for s in scores)
        total_questions_attempted = sum(
            Questions.query.filter_by(quiz_id=s.quiz_id).count() for s in scores
        )
        # Subject-wise performance
        subject_stats = {}
        for s in scores:
            quiz = Quiz.query.get(s.quiz_id)
            if not quiz:
                continue
            chapter = Chapter.query.get(quiz.ch_id)
            subject = Subject.query.get(chapter.subject_id) if chapter else None
            sub_name = subject.sub_name if subject else "Unknown"
            num_questions = Questions.query.filter_by(quiz_id=quiz.qz_id).count()
            if sub_name not in subject_stats:
                subject_stats[sub_name] = {"correct": 0, "total": 0}
            subject_stats[sub_name]["correct"] += s.total_sc
            subject_stats[sub_name]["total"] += num_questions

        # Month-wise quizzes attempted (for pie chart)
        from collections import Counter
        from datetime import datetime
        months = [datetime.strptime(quiz.date, "%Y-%m-%d").strftime("%b") 
                  for quiz in (Quiz.query.get(s.quiz_id) for s in scores) if quiz]
        month_counts = Counter(months)

        return {
            "total_attempted": total_attempted,
            "total_quizzes": total_quizzes,
            "total_correct": total_correct,
            "total_questions_attempted": total_questions_attempted,
            "subject_stats": subject_stats,
            "month_counts": month_counts
        }, 200
