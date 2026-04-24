from django.shortcuts import render

# Create your views here.
from django.http import FileResponse
from django.shortcuts import render,  redirect
from .models import *
from . import forms
from django.contrib import messages
from django.contrib.auth import logout
from django.views.decorators.cache import cache_control
from base64 import b64decode
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def questadd(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        if request.session.has_key('role_id'):
            role_id = request.session['role_id']

            if (role_id == '0' or role_id == '4') == False:
                return redirect('logout_exam')

        fsel_dt = get_fselect()
        udata = get_user_data(uid)
        issn = request.session['issn']
        issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
        itm = request.session['itm']
        if issn > datetime.datetime.now() - timedelta(minutes=itm):
            cdtm = datetime.datetime.now()
            cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
            request.session['issn'] = cdtm
        else:
            return redirect('logout_exam')
        #uid = "1070917"
        uagt = request.META.get('HTTP_USER_AGENT')
        if request.session.has_key('uagt'):
            if  request.session['uagt'] != uagt:
                return redirect('logout_exam')
        fm2_hide = "true"
        if request.session.has_key('fm2'):
            fm_id = request.session['fm2']
            fm2_hide = "false"
        qbv_id = 1
        llgn = 0
        if request.session.has_key('llgn'):
            llgn = request.session['llgn']
        if request.session.has_key('qbview'):
            qbv_id = request.session['qbview']
        qb_qdt = get_qbqdt(qbv_id)
        b_name = get_master(qbv_id, 'quest_module')
        qbdt = get_qbank()
        init_qdt = {'mandt': False}
        if request.session.has_key('qed'):
            qed = request.session['qed']
            init_qdt = get_dtqid(qed)
        form = forms.add_quest(initial=init_qdt)
        form1 = forms.q_bank()
        if request.method == 'POST':
            form = forms.add_quest(request.POST)
            form1 = forms.q_bank(request.POST)
            if form.is_valid():
                if request.session.has_key('qed'):

                    q_update(form.cleaned_data, qed, uid, qbv_id)
                    del request.session['qed']
                else:
                    qsave(form.cleaned_data, uid, qbv_id)

                return redirect('quest_add')
            if form1.is_valid():
                qbsave(form1.cleaned_data)
                if request.session.has_key('fm2'):
                    del request.session['fm2']
                return redirect('quest_add')
        
            bt_key = request.POST.keys()
            
            for ks in bt_key:

                if ks[:2] == 'vb':
                    print('vb')
                    request.session['qbview'] = ks[2:]
                    return redirect('quest_add')
                if ks[:2] == 'ab':
                    print('ab')

                if ks[:2] == 'fm':
                    print('new')
                    request.session['fm2'] = ks[2:]
                    return redirect('quest_add')
                if ks[:1] == 'e':
                    # print('qe')
                    request.session['qed'] = ks[1:]
                    return redirect('quest_add')
                if ks[:1] == 'x':
                    delk = del_q(ks[1:])
                    print(delk)
                    return redirect('quest_add')
        contxt = {'form': form, 'edit': 0, 'udt': udata,
                  'b_name': b_name, 'form1': form1, 'qbdt': qbdt, 'fm2_h': fm2_hide, 'qb_qdt': qb_qdt,'llgn':llgn}
        return render(request, 'questionBank.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def questsho(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        if request.session.has_key('role_id'):
            role_id = request.session['role_id']
            if role_id == '0' or role_id == '4':
                udata = get_user_data(uid)
                qdt = get_qdata(uid, '')
                issn = request.session['issn']
                issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                itm = request.session['itm']
                if issn > datetime.datetime.now() - timedelta(minutes=itm):
                    cdtm = datetime.datetime.now()
                    cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                    request.session['issn'] = cdtm
                else:
                    return redirect('logout_exam')
                # print(qdt)
                uagt = request.META.get('HTTP_USER_AGENT')
                if request.session.has_key('uagt'):
                    if  request.session['uagt'] != uagt:
                        return redirect('logout_exam')
                contxt = {'qdt': qdt, 'udt': udata}
                if request.method != 'POST':
                    bt_key = request.GET.keys()
                    for ks in bt_key:
                        if ks[0] == 'e':
                            request.session['eid'] = ks[1:]
                            return redirect('quest_edit')
                        if ks[0] == 'x':
                            del_q(ks[1:])
                            return redirect('quest_show')

                return render(request, 'questionBank.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def qedit(request):
    if request.session.has_key('eid'):
        eid = request.session['eid'] 
        if request.session.has_key('uid'):
            uid = request.session['uid']
            if request.session.has_key('role_id'):
                role_id = request.session['role_id']
                if role_id == '0' or role_id == '4':
                    uagt = request.META.get('HTTP_USER_AGENT')
                    if request.session.has_key('uagt'):
                        if  request.session['uagt'] != uagt:
                            return redirect('logout_exam')
                    issn = request.session['issn']
                    issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                    itm = request.session['itm']
                    if issn > datetime.datetime.now() - timedelta(minutes=itm):
                        cdtm = datetime.datetime.now()
                        cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                        request.session['issn'] = cdtm
                    else:
                        return redirect('logout_exam')
                    init_q = get_dtqid(eid)
                    udata = get_user_data(uid)
                    # print(init_q)
                    form = forms.add_quest(initial=init_q)
                    if request.method == 'POST':
                        form = forms.add_quest(request.POST)
                        if form.is_valid():

                            #bt_key = request.POST.keys()
                            q_update(form.cleaned_data, eid, uid)
                            return redirect('quest_show')
                    contxt = {'form': form, 'edit': 1, 'udt': udata}
                    return render(request, 'questionAdd.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def adduser(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        if request.session.has_key('role_id'):
            role_id = request.session['role_id']
            if role_id == '0':
                udata = get_user_data(uid)
                issn = request.session['issn']
                issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                itm = request.session['itm']
                uagt = request.META.get('HTTP_USER_AGENT')
                if request.session.has_key('uagt'):
                    if  request.session['uagt'] != uagt:
                        return redirect('logout_exam')       
                if issn > datetime.datetime.now() - timedelta(minutes=itm):
                    cdtm = datetime.datetime.now()
                    cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                    request.session['issn'] = cdtm
                else:
                    return redirect('logout_exam')
                rolei = {'pu': '1', 'nu': '2', 'fu': '4', 'au': '0'}
                rolec = {'pu': 'Participant', 'nu': 'Nodal Officer', 'fu': 'Faculty'}
                exm_id = 0
                msg = ''
                eid = ''
                init_dt = []
                if request.session.has_key('eid'):
                    eid = request.session['eid']
                    init_dt = get_dt_user(eid)
                if request.session.has_key('msg'):
                    msg = request.session['msg']
                if request.session.has_key('exm_id'):
                    exm_id = request.session['exm_id']
                exm_name = get_master(exm_id, 'exam')

                form = forms.user()
                if eid != '':
                    form = forms.user(initial=init_dt)
                role_d = 'User'
                ex_uad = '0'
                qdt = []
                if request.session.has_key('ex_uad'):
                    ex_uad = request.session['ex_uad']
                    if ex_uad == 'fu':
                        form = forms.ex_fuser()
                        if eid != '':
                            form = forms.ex_fuser(initial=init_dt)
                    else:
                        form = forms.exuser()
                        if eid != '':
                            form = forms.exuser(initial=init_dt)

                    role_d = rolec[ex_uad]
                    qdt = get_ex_udt(exm_id, rolei[ex_uad])
                else:
                    if request.session.has_key('role_id'):
                        role_id = request.session['role_id']
                        if role_id != 0:
                            return redirect('exam_manage')
                    qdt = get_users_data()

                if request.method == 'POST':
                    if request.session.has_key('ex_uad'):
                        form = forms.exuser(request.POST)
                    else:
                        form = forms.user(request.POST)
                    if form.is_valid():
                        if eid != '':
                            edit_user(form.cleaned_data, eid, rolei[ex_uad])
                        else:
                            msg = user_save(form.cleaned_data, exm_id, rolei[ex_uad])
                            request.session['msg'] = msg
                        if request.session.has_key('eid'):
                            del request.session['eid']
                        return redirect('user_add')
                
                    bt_key = request.POST.keys()
                    for ks in bt_key:
                        if ks[0] == 'e':
                            print('edit')
                            request.session['eid'] = ks[1:]
                            return redirect('user_add')
                        if ks[0] == 'x':
                            del_user(ks[1:])
                            return redirect('user_add')
                # print(rolei[ex_uad])
                contxt = {'form': form, 'udt': udata,
                        'msg': msg, 'exm_name': exm_name, 'role': role_d, 'qdt': qdt, 'role_id': role_id}
                return render(request, 'addUser.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def users_show(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        if request.session.has_key('role_id'):
            role_id = request.session['role_id']
            if role_id == '0':
                qdt = get_users_data()
                udt = get_user_data(uid)
                issn = request.session['issn']
                uagt = request.META.get('HTTP_USER_AGENT')
                if request.session.has_key('uagt'):
                    if  request.session['uagt'] != uagt:
                        return redirect('logout_exam')
                issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                itm = request.session['itm']
                if issn > datetime.datetime.now() - timedelta(minutes=itm):
                    cdtm = datetime.datetime.now()
                    cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                    request.session['issn'] = cdtm
                else:
                    return redirect('logout_exam')
                exm_name = ''
                if request.method != 'POST':
                    bt_key = request.GET.keys()
                    for ks in bt_key:
                        if ks[0] == 'e':
                            print('edit')
                            request.session['eid'] = ks[1:]
                            return redirect('user_edit')
                        if ks[0] == 'x':
                            del_user(ks[1:])
                            return redirect('users_manage')
                contxt = {'qdt': qdt, 'udt': udt, 'exm_name': exm_name}
                return render(request, 'userBank.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def uedit(request):
    if request.session.has_key('eid'):
        eid = request.session['eid']
        if request.session.has_key('uid'):
            uid = request.session['uid']
            if request.session.has_key('role_id'):
                role_id = request.session['role_id']
                if role_id == '0':
                    udt = get_user_data(uid)
                    init_q = get_dt_user(eid)
                    issn = request.session['issn']
                    issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                    itm = request.session['itm']
                    uagt = request.META.get('HTTP_USER_AGENT')
                    if request.session.has_key('uagt'):
                        if  request.session['uagt'] != uagt:
                            return redirect('logout_exam')
                    if issn > datetime.datetime.now() - timedelta(minutes=itm):
                        cdtm = datetime.datetime.now()
                        cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                        request.session['issn'] = cdtm
                    else:
                        return redirect('logout_exam')
                    # print(init_q)
                    form = forms.euser(initial=init_q)
                    if request.method == 'POST':
                        form = forms.euser(request.POST)
                        if form.is_valid():

                            #bt_key = request.POST.keys()
                            edit_user(form.cleaned_data, eid)
                            return redirect('users_manage')
                    contxt = {'form': form, 'edit': 1, 'udt': udt}
                    return render(request, 'addUser.html', contxt)
    return redirect('logout_exam')



def login_exm(request):
    form = forms.login()

    resp = {}
    edt = get_exm_data()
    cnts = get_exam_cont()
    #print(cnts)
    if request.method == 'POST':
        form = forms.login(request.POST)
        if form.is_valid():
            key = "LefjQ2pEXmiy/nNZvEJ43i8hJuaAnzbA1Cbn1hOuAgA="
            iv = "1020304050607080"
            paswd = form.cleaned_data['passwd']
            ciphertext = b64decode(paswd)
            derived_key = b64decode(key)
            cipher = AES.new(derived_key, AES.MODE_CBC, iv.encode('utf-8'))
            decrypted_data = cipher.decrypt(ciphertext)
            pasw = unpad(decrypted_data, 16).decode("utf-8")
            #bt_key = request.POST.keys()
            logndt = {'userid':form.cleaned_data['userid'],'passwd':pasw}
            resp = check_user(logndt) 
            print(logndt)
            #request.session.delete(nkey)
            
            if resp['msg'] == 'ok': 
                request.session.cycle_key()
                request.session['uagt'] = request.META.get('HTTP_USER_AGENT')
                udata = get_user_data(resp['uid'])
                nkey = request.session._session_key
                log_sts = get_logsts(resp['uid'],nkey)
                # #print(log_sts['llgn'][0])

                if log_sts['sts'] == 'old':
                    for sess in log_sts['slst']:
                        request.session.delete(sess)
                #save_log(udata,resp,log_sts)
                llgns = log_sts['llgn']
                llgns = llgns.strftime("%d-%m-%Y %H:%M")
                cdtm = datetime.datetime.now()
                cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                request.session['issn'] = cdtm
                # this is idle session time in minutes 
                request.session['itm'] = 10
                request.session['llgn'] = llgns
                request.session['uid'] = resp['uid']
                request.session['role_id'] = resp['role']
                request.session['exm_id'] = udata['exm_id']
                
                
                if resp['role'] == '0':

                    return redirect('exam_manage')
                if resp['role'] == '2':
                    request.session['ex_uad'] = 'pu'
                    return redirect('user_add')
                if(resp['role']) == '1':
                    if udata['exm_id'] == '':
                        resp['msg'] = 'Sorry Not Registered for any Examination'
                    else:
                        
                        return redirect('instructs')
                if(resp['role']) == '4':

                    return redirect('quest_add')
            if resp['msg'] == 'temp':
                request.session['uid'] = resp['uid']
                return redirect('pass_ch')
    contxt = {'form': form, 'resp': resp, 'edt': edt, 'cnts': cnts}
    return render(request, 'examLogin.html', contxt)


def logout_exm(request):

    logout(request)
   
    return redirect('login_exam')


@cache_control(no_cache=True, must_revalidate=True)
def q_paper(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        issn = request.session['issn']
        itm = request.session['itm']
        if issn > datetime.datetime.now() - timedelta(minutes=20):
            request.session['issn'] = datetime.datetime.now()
        else:
            return redirect('logout_exam')
        udata = get_user_data(uid)
        exm_id = udata['exm_id']
        issn = request.session['issn']
        issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
        itm = request.session['itm']
        uagt = request.META.get('HTTP_USER_AGENT')
        if request.session.has_key('uagt'):
            if  request.session['uagt'] != uagt:
                return redirect('logout_exam')
        if issn > datetime.datetime.now() - timedelta(minutes=itm):
            cdtm = datetime.datetime.now()
            cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
            request.session['issn'] = cdtm
        else:
            return redirect('logout_exam')
        qdt = get_qex_data(exm_id, uid)
        exm_ftm = get_datetm(exm_id, 't')
        exm_date = exm_ftm[:-9]
        # print(exm_ftm)

        is_exm_tm = get_exm_sts(exm_id)
        exm_sts = get_submtd_sts(uid, exm_id)
        if exm_sts == False:
            if request.session.has_key('uid'):
                del request.session['uid']
            return redirect('logout_exam')
        if is_exm_tm == 0:
            if request.session.has_key('uid'):
                del request.session['uid']
            return redirect('logout_exam')
        if request.method == 'POST':
            bt_key = request.POST.keys()
            save_ans(udata['exm_id'], uid, bt_key)
            return redirect('quest_paper')
        contxt = {'udt': udata, 'qdt': qdt,
                  'exm_ftm': exm_ftm, 'exdate': exm_date}
        return render(request, 'userQuestionPaper.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def exam_dboard(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        if request.session.has_key('role_id'):
                role_id = request.session['role_id']
                if role_id == '0':
                    udata = get_user_data(uid)
                    issn = request.session['issn']
                    issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                    itm = request.session['itm']
                    uagt = request.META.get('HTTP_USER_AGENT')
                    if request.session.has_key('uagt'):
                        if  request.session['uagt'] != uagt:
                            return redirect('logout_exam')
                    if issn > datetime.datetime.now() - timedelta(minutes=itm):
                        cdtm = datetime.datetime.now()
                        cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                        request.session['issn'] = cdtm
                    else:
                        return redirect('logout_exam')
                    pdt = get_dbd_dt('p')
                    fsdt = get_dbd_dt('f')
                    qdt = get_dbd_qdt()
                    llgn = 0
                    if request.session.has_key('llgn'):
                        llgn = request.session['llgn']
                    if request.method != 'POST':
                        bt_key = request.GET.keys()
                        for ks in bt_key:
                            if ks[:2] == 'pa':
                                print('padd')
                                request.session['exm_id'] = ks[2:]
                                return redirect('user_add')
                            if ks[:2] == 'pe':
                                print('pedit')
                                request.session['exm_id'] = ks[2:]
                                return redirect('ex_user_edit')
                            if ks[:2] == 'fa':
                                print('fadd')
                                #request.session['eid'] = ks[1:]
                                # return redirect('quest_edit')
                            if ks[:2] == 'fe':
                                print('fedit')
                                # del_q(ks[1:])
                                # return redirect('quest_show')
                    contxt = {'udt': udata, 'pdt': pdt, 'fsdt': fsdt, 'qdt': qdt,'llgn':llgn}
                    return render(request, 'examDboard.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def uex_edit(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        if request.session.has_key('role_id'):
                role_id = request.session['role_id']
                if role_id == '0':
                    exm_id = 0
                    msg = ''
                    issn = request.session['issn']
                    issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                    itm = request.session['itm']
                    if issn > datetime.datetime.now() - timedelta(minutes=itm):
                        cdtm = datetime.datetime.now()
                        cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                        request.session['issn'] = cdtm
                    else:
                        return redirect('logout_exam')
                    if request.session.has_key('msg'):
                        msg = request.session['msg']
                    if request.session.has_key('exm_id'):
                        exm_id = request.session['exm_id']
                    exm_name = get_master(exm_id, 'exam')
                    uagt = request.META.get('HTTP_USER_AGENT')
                    if request.session.has_key('uagt'):
                        if  request.session['uagt'] != uagt:
                            return redirect('logout_exam')
                    qdt = get_uex_data(exm_id)
                    udt = get_user_data(uid)
                    if request.method != 'POST':
                        bt_key = request.GET.keys()
                        for ks in bt_key:
                            if ks[0] == 'e':
                                print('edit')
                                request.session['eid'] = ks[1:]
                                return redirect('user_edit')
                            if ks[0] == 'x':
                                del_uex(ks[1:])
                                return redirect('ex_user_edit')
                    contxt = {'qdt': qdt, 'udt': udt, 'exm_name': exm_name}
                    return render(request, 'userBank.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def instr(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        #uid = '101070917'
        
        if request.session.has_key('role_id'):
            role_id = request.session['role_id']
            if role_id == '1':
                if request.session.has_key('exm_id'):
                    exm_id = request.session['exm_id']
                llgn = 0
                if request.session.has_key('llgn'):
                    llgn = request.session['llgn']
                issn = request.session['issn']
                issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                itm = request.session['itm']
                uagt = request.META.get('HTTP_USER_AGENT')
                if request.session.has_key('uagt'):
                    if  request.session['uagt'] != uagt:
                        return redirect('logout_exam')
                if issn > datetime.datetime.now() - timedelta(minutes=itm):
                    cdtm = datetime.datetime.now()
                    cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                    request.session['issn'] = cdtm
                else:
                    return redirect('logout_exam')
                exm_ftm = get_datetm(exm_id, 'f') 
                udt = get_user_data(uid)
                exm_name = get_master(exm_id, 'exam')
                is_exm_tm = get_exm_sts(exm_id)
                #print(is_exm_tm)
                is_submtd = get_submtd_sts(uid, exm_id)
                #print(is_submtd)
                emexdt = get_emexdt(uid) 
                mssg = 'Refresh page for Question Paper'
                if is_submtd:
                    if is_exm_tm:
                        #print('hi')
                        return redirect('quest_paper')
                    else:
                        mssg = 'You are not in Examination schedule Time'
                

                contxt = {'exm_name': exm_name,
                        'exm_ftm': exm_ftm, 'mssg': mssg, 'udt': udt,'emexdt':emexdt,'llgn':llgn}
                return render(request, 'exam_welcome.html', contxt)
    #st_time = get_
    return redirect('logout_exam')


@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def submitex(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        if request.session.has_key('role_id'):
            role_id = request.session['role_id']
            if role_id == '1':
                #uid = '101070917'
                exm_id = 1
                udt = get_user_data(uid)
                if request.session.has_key('exm_id'):
                    exm_id = request.session['exm_id']
                issn = request.session['issn']
                issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                itm = request.session['itm']
                if issn > datetime.datetime.now() - timedelta(minutes=itm):
                    cdtm = datetime.datetime.now()
                    cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                    request.session['issn'] = cdtm
                else:
                    return redirect('logout_exam')
                uagt = request.META.get('HTTP_USER_AGENT')
                if request.session.has_key('uagt'):
                    if  request.session['uagt'] != uagt:
                        return redirect('logout_exam')
                exm_ftm = get_datetm(exm_id, 't')
                exm_date = exm_ftm[:-9]
                exm_name = get_master(exm_id, 'exam')
                form = forms.exSubmit(initial={'is_exit': False})
                if request.method == 'POST':
                    form = forms.exSubmit(request.POST)
                    if form.is_valid():
                        # print(form.cleaned_data)
                        if form.cleaned_data['is_exit'] == 'True':
                            send_result(uid, exm_id)
                            if request.session.has_key('uid'):
                                del request.session['uid']
                            return redirect('logout_exam')
                        else:
                            return redirect('quest_paper')

                contxt = {'exm_name': exm_name, 'udt': udt,
                        'form': form, 'exdate': exm_date}
                return render(request, 'exSubmit.html', contxt)
    #st_time = get_
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def exam_add(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        
        if request.session.has_key('role_id'):
            role_id = request.session['role_id']
            if role_id == '0':
            
                udata = get_user_data(uid)
                form = forms.exam()
                resp = {}
                issn = request.session['issn']
                issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                itm = request.session['itm']
                if issn > datetime.datetime.now() - timedelta(minutes=itm):
                    cdtm = datetime.datetime.now()
                    cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                    request.session['issn'] = cdtm
                else:
                    return redirect('logout_exam')
                uagt = request.META.get('HTTP_USER_AGENT')
                if request.session.has_key('uagt'):
                    if  request.session['uagt'] != uagt:
                        return redirect('logout_exam')
                if request.method == 'POST':
                    form = forms.exam(request.POST)
                    if form.is_valid():
                        save_exm(form.cleaned_data)
                        #bt_key = request.POST.keys()
                        #resp = check_user(form.cleaned_data)
                        return redirect('add_exam')
                contxt = {'udt': udata, 'form': form}
                return render(request, 'trainingAssmt.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def exam_view(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        if request.session.has_key('role_id'):
            role_id = request.session['role_id']
            if role_id == '0':
                issn = request.session['issn']
                issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                itm = request.session['itm']
                if issn > datetime.datetime.now() - timedelta(minutes=itm):
                    cdtm = datetime.datetime.now()
                    cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                    request.session['issn'] = cdtm
                else:
                    return redirect('logout_exam')
                uagt = request.META.get('HTTP_USER_AGENT')
                if request.session.has_key('uagt'):
                    if  request.session['uagt'] != uagt:
                        return redirect('logout_exam')
                udt = get_user_data(uid)
                usr_typ_list = ['na', 'pa', 'fa']
                if request.session.has_key('role_id'):
                    role_id = request.session['role_id']
                    if (role_id == '0' or role_id == '2') == False:
                        return redirect('login_exam')
                exdt = get_exam_view()
                form = forms.exam()
                if request.session.has_key('exm_ed'):
                    exm_ed = request.session['exm_ed']
                    # print('sess')
                    edata = get_exdata_id(exm_ed)
                    form = forms.exam(initial=edata)
                llgn = 0
                if request.session.has_key('llgn'):
                    llgn = request.session['llgn']
                if request.method == 'POST':
                    form = forms.exam(request.POST)
                    if form.is_valid():

                        if request.session.has_key('exm_ed'):
                            update_exm(form.cleaned_data, exm_ed)
                            del request.session['exm_ed']
                        else:
                            save_exm(form.cleaned_data)
                        return redirect('exam_manage')

                else:
                    bt_key = request.GET.keys()
                    # print(bt_key)
                    for ks in bt_key:
                        request.session['exm_id'] = ks[2:]
                        if ks[:2] == 'pa':
                            print('padd')
                            ex_uad = 'pu'

                        if ks[:2] == 'fa':
                            # print('fadd')
                            ex_uad = 'fu'

                        if ks[:2] == 'na':
                            # print('fadd')
                            ex_uad = 'nu'

                        if ks[:2] in usr_typ_list:
                            if request.session.has_key('eid'):
                                del request.session['eid']
                            if request.session.has_key('msg'):
                                del request.session['msg']
                            request.session['ex_uad'] = ex_uad
                            return redirect('user_add')

                        if ks[:2] == 'ma':
                            return redirect('q_p_pub')

                        if ks[:2] == 'rv':
                            return redirect('result_exm')
                        if ks[:2] == 'ee':

                            request.session['exm_ed'] = ks[2:]
                            print('fedit')
                            return redirect('exam_manage')
                contxt = {'udt': udt, 'edt': exdt, 'role': role_id, 'form': form,'llgn':llgn}
                return render(request, 'trngAssessment.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def module_add(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        if request.session.has_key('role_id'):
            role_id = request.session['role_id']
            if role_id == '0':
                #uid = '101070917'
                exm_id = 1
                issn = request.session['issn']
                issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                itm = request.session['itm']
                if issn > datetime.datetime.now() - timedelta(minutes=itm):
                    cdtm = datetime.datetime.now()
                    cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                    request.session['issn'] = cdtm
                else:
                    return redirect('logout_exam')
                uagt = request.META.get('HTTP_USER_AGENT')
                if request.session.has_key('uagt'):
                    if  request.session['uagt'] != uagt:
                        return redirect('logout_exam')
                if request.session.has_key('exm_id'):
                    exm_id = request.session['exm_id']
                mdt = get_modl_data()

                udt = get_user_data(uid)
                exm_name = get_master(exm_id, 'exam')
                if request.method != 'POST':
                    bt_key = request.GET.keys()
                    # print(bt_key)
                    for ks in bt_key:
                        if ks[:2] == 'pa':
                            print('padd')
                            request.session['exm_id'] = ks[2:]
                            return redirect('user_add')
                        if ks[:2] == 'ma':
                            # print('pedit')
                            request.session['exm_id'] = ks[2:]
                            return redirect('add_module')
                        if ks[:2] == 'fa':
                            # print('fadd')
                            request.session['exm_id'] = ks[2:]
                            request.session['fa'] = ks[:2]
                            return redirect('user_add')
                        if ks[:2] == 'fe':
                            print('fedit')
                contxt = {'exm_name': exm_name, 'udt': udt, 'mdt': mdt}
                return render(request, 'moduleAdd.html', contxt)
    #st_time = get_
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def res_exm(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        if request.session.has_key('role_id'):
            role_id = request.session['role_id']
            if role_id == '0':
                exm_id = 1
                
                if request.session.has_key('exm_id'):
                    exm_id = request.session['exm_id']
                if request.session.has_key('role_id'):
                    role = request.session['role_id']
                rdt = get_result(exm_id, uid, role)
                # print(rdt)
                udt = get_user_data(uid)
                uagt = request.META.get('HTTP_USER_AGENT')
                if request.session.has_key('uagt'):
                    if  request.session['uagt'] != uagt:
                        return redirect('logout_exam')
                # exm_sts = get_submtd_sts(uid, exm_id)
                # if exm_sts == True:
                #     return redirect('login_exam')
                exm_name = get_master(exm_id, 'exam')
                fnm = 'res_' + exm_name+'.pdf'
                saved_f = send_pdf_res(exm_id, exm_name, rdt)

                contxt = {'exm_name': exm_name, 'udt': udt, 'rdt': rdt, 'role': role}
                return FileResponse(saved_f, filename=fnm, as_attachment=True, content_type='application/pdf')
        #return render(request, 'results.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def qbank_add(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        if request.session.has_key('role_id'):
            role_id = request.session['role_id']
            if role_id == '0':
                issn = request.session['issn']
                issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                itm = request.session['itm']
                uagt = request.META.get('HTTP_USER_AGENT')
                if request.session.has_key('uagt'):
                    if  request.session['uagt'] != uagt:
                        return redirect('logout_exam')
                if issn > datetime.datetime.now() - timedelta(minutes=itm):
                    cdtm = datetime.datetime.now()
                    cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                    request.session['issn'] = cdtm
                else:
                    return redirect('logout_exam')
                qbdt = get_qbank()
                sbdt = chq_js('subject')
                ctdt = chq_js('catg')

                if request.method == 'POST':
                    bt_key = request.POST.keys()
                    for btk in bt_key:
                        sel = request.POST.get(btk)
                        #print(btk, sel)
                else:
                    bt_key = request.GET.keys()
                    # print(bt_key)
                contxt = {'qbdt': qbdt, 'sbdt': sbdt, 'ctdt': ctdt}
                return render(request, 'addQuestionBank.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def q_bselect(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        if request.session.has_key('role_id'):
            role_id = request.session['role_id']
            if role_id == '0':
                qb_msg = ''
                issn = request.session['issn']
                issn = datetime.datetime.strptime(issn,'%Y-%m-%d %H:%M:%S')
                itm = request.session['itm']
                uagt = request.META.get('HTTP_USER_AGENT')
                if request.session.has_key('uagt'):
                    if  request.session['uagt'] != uagt:
                        return redirect('logout_exam')
                if issn > datetime.datetime.now() - timedelta(minutes=itm):
                    cdtm = datetime.datetime.now()
                    cdtm = cdtm.strftime('%Y-%m-%d %H:%M:%S')
                    request.session['issn'] = cdtm
                else:
                    return redirect('logout_exam')
                if request.session.has_key('qb_msg'):
                    qb_msg = request.session['qb_msg']
                if request.session.has_key('exm_id'):
                    exm_id = request.session['exm_id']
                if request.session.has_key('role_id'):
                    role = request.session['role_id']
                exm_name = get_master(exm_id, 'exam')
                qbdt = get_qbank_cat(exm_id)
                qn = get_qtarg(exm_id)
                # print(qbdt)
                msg_q = ''
                if request.session.has_key('msg_q'):
                    msg_q = request.session['msg_q']
                if request.method == 'POST':
                    bt_key = request.POST.keys()
                    fdt = request.POST
                    for ks in bt_key:
                        if ks[:2] == 'sv':
                            qbid = ks[2:]

                            ckey = 'ci' + qbid
                            mkey = 'mi' + qbid
                            ekey = 'ei' + qbid
                            adt = int(fdt[ckey])+int(fdt[mkey])+int(fdt[ekey])
                            qsel = str(adt) + '-a,' + str(fdt[ckey]) + '-c,' + \
                                str(fdt[mkey]) + '-m,' + str(fdt[ekey]) + '-e'
                            save_sel(exm_id, qbid, qsel)
                            request.session['qb_msg'] = ''
                            return redirect('q_p_pub')
                        if ks == 'publish':
                            for qbtd in qbdt:
                                if qbtd['name'] == 'total':
                                    selq_tot = int(qbtd['aqsel'])
                                    if int(qn) == selq_tot:
                                        # print('yes')
                                        request.session['qb_msg'] = 'yes'
                                        msg_q = pub_qpaper(exm_id)
                                        request.session['msg_q'] = msg_q
                                        # print(msg_q)
                                        return redirect('q_p_pub')
                                    else:
                                        request.session['qb_msg'] = 'no'
                                        # print('no')
                                        return redirect('q_p_pub')
                            # print('pub')

                contxt = {'qbdt': qbdt, 'exm_name': exm_name,
                        'qn': qn, 'qb_msg': qb_msg, 'msg_q': msg_q}
                return render(request, 'setupExamPaper.html', contxt)
    return redirect('logout_exam')

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def forpass(request):
    form = forms.forgps()

    resp = {}
    
    #print(cnts)
    if request.method == 'POST':
        form = forms.forgps(request.POST)
        if form.is_valid():
            resp = send_cred(form.cleaned_data)
            
    contxt = {'form': form, 'resp': resp}
    return render(request, 'exam_forgPass.html', contxt)

#def traing(request):

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def chpasswd(request):
    if request.session.has_key('uid'):
        uid = request.session['uid']
        
        form = forms.Changepass()
        resp = {}
        if request.method == 'POST':
            form = forms.Changepass(request.POST)
            if form.is_valid():
                
                resp = setpass(uid,form.cleaned_data)
                print(resp)
        contxt = {'form': form, 'resp': resp}
        return render(request, 'exam_setPass.html', contxt)    
    return redirect('logout_exam')