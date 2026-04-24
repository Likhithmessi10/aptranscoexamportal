
from django.contrib import admin
from django.urls import path
from . import views

# This is Aptransco Online Examination Application
# Author Balivada Sesibhuahan Rao
# Features
#           user Management, exam management and question management


urlpatterns = [

    path('quest_add', views.questadd, name='quest_add'),
    path('quest_show', views.questsho, name='quest_show'),
    path('user_add', views.adduser, name='user_add'),
  
    path('quest_edit', views.qedit, name='quest_edit'),
    path('user_edit', views.uedit, name='user_edit'),
    path('login_exam', views.login_exm, name='login_exam'),
    path('quest_paper', views.q_paper, name='quest_paper'),
    path('logout_exam', views.logout_exm, name='logout_exam'),
    path('exm_dboard', views.exam_dboard, name='exm_dboard'),
    path('ex_user_edit', views.uex_edit, name='ex_user_edit'),
    path('instructs', views.instr, name='instructs'),
    path('exm_submit', views.submitex, name='exm_submit'),
    path('add_exam', views.exam_add, name='add_exam'),
    path('exam_manage', views.exam_view, name='exam_manage'),
    path('add_module', views.module_add, name='add_module'),
    path('result_exm', views.res_exm, name='result_exm'),
    path('add_qbank', views.qbank_add, name='add_qbank'),
    path('q_p_pub', views.q_bselect, name='q_p_pub'),
    path('forg_pass', views.forpass,name = 'forg_pass'),
    path('pass_ch',views.chpasswd,name = 'pass_ch'),

]
'''
path('result_view', views.result,name = 'result_view'),
path('login_exm', views.login_exm, name='login_exm'),
    path('quest_add', views.quest, name='quest_exm'),
    path('logout_exm', views.lgout_exm, name='logout_exm'),
    path('quest_edit', views.quest_edt, name='quest_edit'),
    path('test_exm', views.test, name='test_exm'),
    path('instr_exm', views.instr, name='instr_exm'),
    path('otp_opt', views.otpv, name='otp_opt'),
    path('exit_exm', views.exit_e, name='exit_exm'),
    path('log_adm', views.login_adm, name='log_adm'),
    path('adm_view', views.adm_v, name='adm_view'),
'''
