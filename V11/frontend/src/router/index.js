import { createRouter, createWebHistory } from 'vue-router'
import LoginForm from '@/components/LoginForm.vue'
import AdminDashboard from '@/components/AdminDashboard.vue'
import UserDashboard from '@/components/UserDashboard.vue'
import RegisterForm from '@/components/RegisterForm.vue'
import ForgotPassword from '@/components/ForgotPassword.vue'

import NewSubject from '@/components/NewSubject.vue'
import EditSubject from '@/components/EditSubject.vue'
import ChapterDashboard from '@/components/ChapterDashboard.vue'

import NewChapter from '@/components/NewChapter.vue'
import EditChapter from '@/components/EditChapter.vue'

import QuizzesDashboard from '@/components/QuizzesDashboard.vue'
import NewQuiz from '@/components/NewQuiz.vue'
import EditQuiz from '@/components/EditQuiz.vue'

import QuestionsDashboard from '@/components/QuestionsDashboard.vue'
import NewQuestion from '@/components/NewQuestion.vue'
import EditQuestion from '@/components/EditQuestion.vue'
import AboutQuestion from '@/components/AboutQuestion.vue'

import AdminUsers from '@/components/AdminUsers.vue'
import RegisterUser from '@/components/RegisterUser.vue'
import EditUser from '@/components/EditUser.vue'
import AllQuizzes from '@/components/AllQuizzes.vue'

import UserProfile from '@/components/UserProfile.vue'
import QuizAttempt from '@/components/QuizAttempt.vue'
import Scores from '@/components/Scores.vue'

import AdminSummary from '@/components/AdminSummary.vue'
import UserSummary from '@/components/UserSummary.vue'
import AdminSearchResults from '@/components/AdminSearchResults.vue'
import UserSearchResults from '@/components/UserSearchResults.vue'



const routes = [
  { path: '/login', name: 'Login', component: LoginForm },
  { path: '/register', name: 'Register', component: RegisterForm },
  { path: '/forgot-password', component: ForgotPassword },


  { path: '/admin', name: 'AdminDashboard', component: AdminDashboard },
  { path: '/dashboard', name: 'UserDashboard', component: UserDashboard },

  { path: '/admin/new_subject', component: NewSubject },
  { path: '/admin/edit_subject/:id', component: EditSubject },
  { path: '/admin/subject/:id', component: ChapterDashboard },

  { path: '/admin/subject/:id/new_chapter', component: NewChapter },
  { path: '/admin/subject/:id/edit_chapter/:chapId', component: EditChapter },

  { path: '/admin/chapter/:chapId', component: QuizzesDashboard },
  { path: '/admin/chapter/:chapId/new_quiz', component: NewQuiz },
  { path: '/admin/chapter/:chapId/edit_quiz/:qzId', component: EditQuiz },

  { path: '/admin/quiz/:qzId', component: QuestionsDashboard },
  { path: '/admin/quiz/:qzId/new_question', component: NewQuestion },
  { path: '/admin/quiz/:qzId/edit_question/:qId', component: EditQuestion },
  { path: '/admin/question/:qId', component: AboutQuestion },

  { path: '/admin/users', component: AdminUsers },
  { path: '/admin/users/new', component: RegisterUser },
  { path: '/admin/users/edit/:id', component: EditUser },
  { path: '/admin/quizzes', component: AllQuizzes },

  { path: '/profile', component: UserProfile },
  { path: '/quizzes/:quizId', component: QuizAttempt },
  { path: '/scores', component: Scores },
  
  { path: '/admin/summary', component: AdminSummary },
  { path: '/user_summary', component: UserSummary },
  { path: '/admin/search_results', component: AdminSearchResults },
  { path: '/search_results', component: UserSearchResults },

  { path: '/', redirect: '/login' }
];

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
