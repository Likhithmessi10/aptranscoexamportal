from re import L
from django import forms
from captcha.fields import CaptchaField
from .models import *
from .validators import *


class login(forms.Form):
    userid = forms.CharField( validators=[validate_alnum], widget=forms.TextInput(attrs={'class': 'form-control','autocomplete': 'off'}))
    passwd = forms.CharField(widget=forms.PasswordInput(
        attrs={'class': 'form-control','autocomplete': 'new-password'}))
    captcha = CaptchaField(label='Captcha')

class forgps(forms.Form):
    userid = forms.CharField(validators=[validate_alnum], widget=forms.TextInput(attrs={'class': 'form-control','autocomplete': 'userid'}))
    
    captcha = CaptchaField(label='Captcha')

class admLogin(forms.Form):
    userid = forms.CharField(
        label='Email_ID', widget=forms.TextInput(attrs={'class': 'form__input'}))
    password = forms.CharField(
        label='Password', widget=forms.PasswordInput(attrs={'class': 'form__input'}))
    
class Changepass(forms.Form):
    oldpass = forms.CharField(widget=forms.PasswordInput(
        attrs={'class': 'form-control','autocomplete': 'new-password'}))
    newpass = forms.CharField(validators=[validate_pass], widget=forms.PasswordInput(
        attrs={'class': 'form-control','autocomplete': 'new-password'}))
    retpass = forms.CharField(widget=forms.PasswordInput(
        attrs={'class': 'form-control','autocomplete': 'new-password'})) 

class otp(forms.Form):
    otp = forms.CharField(label='OTP', validators=[
                          validate_alnum], widget=forms.TextInput(attrs={'class': 'form__input'}))


class add_quest(forms.Form):
    question = forms.CharField(label='Question',validators=[validate_alnum], widget=forms.Textarea(
        attrs={'class': 'form-control', 'rows': "3"}))
    choice_a = forms.CharField(
        label='Choice A', validators=[validate_alnum], widget=forms.TextInput(attrs={'class': 'form-control', 'id': 'date'}))
    choice_b = forms.CharField(
        label='Choice B', validators=[validate_alnum], widget=forms.TextInput(attrs={'class': 'form-control', 'id': 'date'}))
    choice_c = forms.CharField(
        label='Choice C', validators=[validate_alnum], widget=forms.TextInput(attrs={'class': 'form-control', 'id': 'date'}))
    choice_d = forms.CharField(
        label='Choice D', validators=[validate_alnum], widget=forms.TextInput(attrs={'class': 'form-control', 'id': 'date'}))
    answer = forms.MultipleChoiceField(label='Answer',  widget=forms.CheckboxSelectMultiple, choices=[('A', 'A'), ('B', 'B'), ('C', 'C'), ('D', 'D')]
                                       )
    catrgy_id = forms.ChoiceField(label='Category', required=False, choices=chq('catg'), widget=forms.Select(
        attrs={'class': 'form-control'}))
    subj_id = forms.ChoiceField(label='Subject', required=False, choices=chq('subject'), widget=forms.Select(
        attrs={'class': 'form-control'}))
    exam_id = forms.ChoiceField(label='Exam', required=False, choices=chq('quest_module'), widget=forms.Select(
        attrs={'class': 'form-control'}))

    mandt = forms.ChoiceField(label='Choice C', choices=[(
        True, 'Yes'), (False, 'No')], required=False, widget=forms.RadioSelect)


class user(forms.Form):
    user_name = forms.CharField(label='Name',validators=[validate_alnum], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    mobile_num = forms.CharField(label='Mobile', validators=[validate_mob], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    user_id = forms.CharField(label='ID Number', validators=[validate_id], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    mail_id = forms.EmailField(label='EMail',  required=False, widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    designation_id = forms.ChoiceField(label='Designation', required=False, choices=chq('desgn'), widget=forms.Select(
        attrs={'class': 'form-control'}))
    role_id = forms.ChoiceField(label='Role', required=False, choices=chq('role'), widget=forms.Select(
        attrs={'class': 'form-control'}))
    comp_id = forms.ChoiceField(label='Company', required=False, choices=chq('comp'), widget=forms.Select(
        attrs={'class': 'form-control'}))


class euser(forms.Form):
    user_name = forms.CharField(label='Name',validators=[validate_alnum], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    mobile_num = forms.CharField(label='Mobile', validators=[validate_mob], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    user_id = forms.CharField(label='ID Number', validators=[validate_id], widget=forms.TextInput(
        attrs={'class': 'form-control', 'readonly': 'readonly'}))
    mail_id = forms.EmailField(label='EMail',  required=False, widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    designation_id = forms.ChoiceField(label='Designation', required=False, choices=chq('desgn'), widget=forms.Select(
        attrs={'class': 'form-control'}))
    role_id = forms.ChoiceField(label='Role', required=False, choices=chq('role'), widget=forms.Select(
        attrs={'class': 'form-control'}))
    comp_id = forms.ChoiceField(label='Company', required=False, choices=chq('comp'), widget=forms.Select(
        attrs={'class': 'form-control'}))


class exeuser(forms.Form):
    user_name = forms.CharField(label='Name',validators=[validate_alnum], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    mobile_num = forms.CharField(label='Mobile', validators=[validate_mob], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    user_id = forms.CharField(label='ID Number', validators=[validate_id], widget=forms.TextInput(
        attrs={'class': 'form-control', 'readonly': 'readonly'}))
    mail_id = forms.EmailField(label='EMail',  required=False, widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    designation_id = forms.ChoiceField(label='Designation', required=False, choices=chq('desgn'), widget=forms.Select(
        attrs={'class': 'form-control'}))
    role_id = forms.ChoiceField(label='Role', required=False, choices=chq('role'), widget=forms.Select(
        attrs={'class': 'form-control', 'readonly': 'readonly'}))
    comp_id = forms.ChoiceField(label='Company', required=False, choices=chq('comp'), widget=forms.Select(
        attrs={'class': 'form-control'}))


class exuser(forms.Form):
    user_name = forms.CharField(label='Name', validators=[validate_alnum], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    mobile_num = forms.CharField(label='Mobile', validators=[validate_mob], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    user_id = forms.CharField(label='ID Number', validators=[validate_id], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    mail_id = forms.EmailField(label='EMail',  required=False, widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    designation_id = forms.ChoiceField(label='Designation', required=False, choices=chq('desgn'), widget=forms.Select(
        attrs={'class': 'form-control'}))

    comp_id = forms.ChoiceField(label='Company', required=False, choices=chq('comp'), widget=forms.Select(
        attrs={'class': 'form-control'}))


class ex_fuser(forms.Form):
    user_name = forms.CharField(label='Name', validators=[validate_alnum], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    mobile_num = forms.CharField(label='Mobile', validators=[validate_mob], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    user_id = forms.CharField(label='ID Number', validators=[validate_idalnum], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    mail_id = forms.EmailField(label='EMail',  required=False, widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    designation_id = forms.ChoiceField(label='Designation', required=False, choices=chq('desgn'), widget=forms.Select(
        attrs={'class': 'form-control'}))

    comp_id = forms.ChoiceField(label='Company', required=False, choices=chq('comp'), widget=forms.Select(
        attrs={'class': 'form-control'}))


class exSubmit(forms.Form):
    is_exit = forms.ChoiceField(label='Do You want to Quit examination', choices=[(
        True, 'Yes'), (False, 'No')], required=False, widget=forms.RadioSelect)


class exam(forms.Form):

    exam_name = forms.CharField(label='Name', validators=[validate_alnum], widget=forms.TextInput(
        attrs={'class': 'form-control'}))

    quest_number = forms.CharField(label='No', validators=[validate_num], widget=forms.TextInput(
        attrs={'class': 'form-control'}))

    from_time = forms.TimeField(label='No', widget=forms.TimeInput(
        attrs={'type': 'time', 'class': 'form-control'}))
    dur_h = forms.ChoiceField(label='', required=False, choices=hr(), widget=forms.Select(
        attrs={'class': 'form-control'}))
    dur_m = forms.ChoiceField(label='', required=False, choices=mn(), widget=forms.Select(
        attrs={'class': 'form-control'}))
    exam_date = forms.DateField(label='exam Date',validators=[validate_newdate], widget=forms.DateInput(
        attrs={'type': 'date', 'class': 'form-control'}))
    #pass_mark = forms.CharField(label='No', validators=[validate_num], widget=forms.TextInput(attrs={'class': 'form-control'}))


class p_user(forms.Form):
    user_name = forms.CharField(label='Name', validators=[validate_alnum], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    mobile_num = forms.CharField(label='Mobile', validators=[validate_mob], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    user_id = forms.CharField(label='ID Number', validators=[validate_id], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    mail_id = forms.EmailField(label='EMail',  required=False, widget=forms.TextInput(
        attrs={'class': 'form-control'}))
    designation_id = forms.ChoiceField(label='Designation', required=False, choices=chq('desgn'), widget=forms.Select(
        attrs={'class': 'form-control'}))
    role_id = forms.ChoiceField(label='Role', required=False, choices=[('1', 'Participant')], widget=forms.Select(
        attrs={'class': 'form-control'}))
    comp_id = forms.ChoiceField(label='Company', required=False, choices=chq('comp'), widget=forms.Select(
        attrs={'class': 'form-control'}))


class q_bank(forms.Form):
    qb_name = forms.CharField(label='Name',validators=[validate_alnum], widget=forms.TextInput(
        attrs={'class': 'form-control'}))
