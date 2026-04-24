from django.db import models, connections
import requests
import datetime
from datetime import date, time
from datetime import timedelta
import string
import random
import calendar
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
import reportlab
import os
import io
from requests.auth import HTTPBasicAuth
import json
from passlib.hash import pbkdf2_sha256
from passlib.utils.binary import ab64_decode
import string
import random

# Create your models here.


def get_fselect():
    print('ok')
    return(1)

def get_ath(uid,passwd):
    url = "http://192.168.0.153:5050/checkCred"
    param = {"user_id":uid,"passwd":passwd}
    fdt = ''
     
    try:
        response = requests.post(url,json=param, verify=False, timeout=60,auth=HTTPBasicAuth('aptrexam', 'Tr@!nS2252'))
        fdt = json.loads(response.text)
        #print(response)
    except:
        print('server bussy')
    print(fdt)
    return(fdt)

def get_passwd(uid):
    url = "http://192.168.0.153:5050/forgotPass"
    param = {"user_id":uid}#,"passwd":passwd}
    fdt = ''
    
    try:
        response = requests.post(url,json=param, verify=False, timeout=60,auth=HTTPBasicAuth('aptrexam', 'Tr@!nS2252'))
        fdt = json.loads(response.text)
        #print(response)
    except:
        print('server bussy')
    return(fdt)

def save_pass(uid,passwd,oldpass):
    url = "http://192.168.0.153:5050/savePass"
    param = {"user_id":uid,"passwd":passwd,"oldpass":oldpass}
    fdt = ''
    
    try:
        response = requests.post(url,json=param, verify=False, timeout=60,auth=HTTPBasicAuth('aptrexam', 'Tr@!nS2252'))
        fdt = json.loads(response.text)
        
    except:
        print('server bussy')
    return(fdt)

def create_pass(ul, ll, nl, sl):
    sp_set = [0, 2, 3, 4, 5, 9, 20, 21, 25]

    low_str = (string.ascii_lowercase)
    upp_str = (string.ascii_uppercase)
    sp_sr = string.punctuation
    nm_sr = string.digits
    sp_str = []
    for i in sp_set:
        sp_str.append(sp_sr[i])
    l_str = [random.choice(low_str) for n in range(ll)]
    u_str = [random.choice(upp_str) for n in range(ul)]
    s_str = [random.choice(sp_str) for n in range(sl)]
    nm_str = [random.choice(nm_sr) for n in range(nl)]

    ps = l_str + u_str + s_str+nm_str
    #pss = ''.join(ps)
    pss = ''.join(random.sample(ps, len(ps)))
#    print(ps,pss)
    return(pss)


def chq(tbname):
    cursor = connections['aptrexam_db'].cursor()
    query = "select  " + tbname + "_id, " + tbname + \
        "_name from aptrexam." + tbname + "_master order by  " + tbname + "_id;"
    cursor.execute(query)
    data = cursor.fetchall()
    #ddt = [('', 'Select Case Type')]
    ddt = []
    if(len(data) > 0):
        for dt in data:
            if str(dt[0]) != '0':
                dts = (dt[0], dt[1])
                ddt.append(dts)
    return (ddt)


def hr():
    ddt = []
    dts = ('', 'HH')
    ddt.append(dts)
    for hr in range(24):
        dts = (str(hr), str(hr))
        ddt.append(dts)
    return(ddt)


def mn():
    ddt = []
    dts = ('', 'MM')
    ddt.append(dts)
    for hr in range(60):
        dts = (str(hr), str(hr))
        ddt.append(dts)
    return(ddt)


def colects():
    cols = ['question', 'choice_a', 'choice_b', 'choice_c', 'choice_d',
            'catrgy_id', 'subj_id',  'quest_module_id',  'admin_id', 'answer', 'mandt']
    return(cols)


def qbsave(dt):
    cursor = connections['aptrexam_db'].cursor()
    query = "INSERT INTO aptrexam.quest_module_master (quest_module_id,quest_module_name) VALUES('0',%s) RETURNING object_id;"
    vars = dt['qb_name'],
    cursor.execute(query, vars)
    object_id = cursor.fetchone()[0]

    query = "UPDATE aptrexam.quest_module_master SET quest_module_id = %s WHERE object_id= %s;"
    vars = (str(object_id), object_id)
    cursor.execute(query, vars)
    return(1)


def qsave(dt, uid, qbid):
    cursor = connections['aptrexam_db'].cursor()
    cols = colects()
    col_s = ''
    col_v = ''
    vars = []
    dt['quest_module_id'] = qbid
    for col in cols:
        col_s += col + ' , '
        col_v += '%s' + ' , '
        for coldt in dt:
            if coldt == col:
                vars.append(dt[col])
        if col == 'admin_id':
            vars.append(uid)
    typ = '2'
    if len(dt['answer']) > 1:
        typ = '1'
    col_s += 'type_id' + ' , '
    col_v += typ + ' , '
    col_s += 'status'
    col_v += ' 1'

    query = "INSERT INTO aptrexam.question_master ( " + \
        col_s + " ) VALUES( " + col_v + " );"
    cursor.execute(query, vars)
    #print(query, vars)
    return(1)

 
def q_update(dt, id, uid, qbid):
    cursor = connections['aptrexam_db'].cursor()
    cols = colects()
    col_s = ''
    col_v = ''
    vars = []
    dt['quest_module_id'] = qbid
    for col in cols:
        col_s += col + ' = ' + '%s' + ' , '

        for coldt in dt:
            if coldt == col:
                vars.append(dt[col])
        if col == 'admin_id':
            vars.append(uid)
    typ = '2'
    if len(dt['answer']) > 1:
        typ = '1'
    col_s += 'type_id' + ' = ' + typ + ' , '

    col_s += "status = '1'"

    vars.append(id)

    query = " UPDATE aptrexam.question_master SET " + col_s + " WHERE object_id= %s"
    cursor.execute(query, vars)
    #print(query, vars)
    return(1)


def del_q(qid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT exam_id from aptrexam.exam_quest WHERE quest_id = %s;"
    vars = qid,
    cursor.execute(query,vars)
    data = cursor.fetchall()
    if len(data)>0:
        return (data[0][0])
    else:
        query = "UPDATE aptrexam.question_master SET  status='0' WHERE object_id= %s;"
        vars = qid,
        cursor.execute(query, vars)
    return(0)


def get_qdata(uid, qid):
    cursor = connections['aptrexam_db'].cursor()
    cols = colects()
    cols.append('type_id')
    col_s = ''
    for col in cols:
        col_s += col + ', '
    col_s = col_s[:-2]
    if uid != '':
        query = "SELECT object_id, " + col_s + \
            " FROM aptrexam.question_master where admin_id = %s and status = '1';"
        vars = uid,
    if qid != '':
        query = "SELECT object_id, " + col_s + \
            " FROM aptrexam.question_master where object_id = %s and status = '1';"
        vars = qid,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    qdt = []
    j = 1
    for dt in data:
        qtd = {}

        qtd['sno'] = j
        k = 1
        for col in cols:
            dtt = dt[k]
            if col == 'catrgy_id':
                dtt = get_master(dt[k], 'catg')
            if col == 'subj_id':
                dtt = get_master(dt[k], 'subject')
            if col == 'exam_id':
                dtt = get_master(dt[k], 'exam')
            if col == 'type_id':
                dtt = get_master(dt[k], 'qtype')
            if col == 'mandt':
                dtt = 'no'
                if dt[k]:
                    dtt = 'yes'

            qtd[col] = dtt
            k += 1
        qtd['ed_id'] = 'e' + str(dt[0])
        qtd['del_id'] = 'x' + str(dt[0])
        qtd['cha'] = 'a' + str(dt[0])
        qtd['chb'] = 'b' + str(dt[0])
        qtd['chc'] = 'c' + str(dt[0])
        qtd['chd'] = 'd' + str(dt[0])
        qtd['che'] = 'e' + str(dt[0])
        j += 1
        qdt.append(qtd)

    return(qdt)


def get_qbqdt(qbid):
    cursor = connections['aptrexam_db'].cursor()
    cols = colects()
    cols.append('type_id')
    col_s = ''
    for col in cols:
        col_s += col + ', '
    col_s = col_s[:-2]
    query = "SELECT object_id, " + col_s + \
            " FROM aptrexam.question_master where quest_module_id = %s and status = '1' order by recd_insertd_date desc;"
    vars = str(qbid),
    cursor.execute(query, vars)
    data = cursor.fetchall()
    qdt = []
    j = 1
    for dt in data:
        qtd = {}

        qtd['sno'] = j
        k = 1
        for col in cols:
            dtt = dt[k]
            if col == 'catrgy_id':
                dtt = get_master(dt[k], 'catg')
            if col == 'subj_id':
                dtt = get_master(dt[k], 'subject')

            if col == 'mandt':
                dtt = 'no'
                if dt[k]:
                    dtt = 'yes'

            qtd[col] = dtt
            k += 1
        qtd['ed_id'] = 'e' + str(dt[0])
        qtd['del_id'] = 'x' + str(dt[0])

        j += 1
        qdt.append(qtd)

    return(qdt)


def get_dtqid(eid):
    cursor = connections['aptrexam_db'].cursor()
    cols = colects()
    col_s = ''
    for col in cols:
        col_s += col + ', '
    col_s = col_s[:-2]
    query = "SELECT  " + col_s + \
        " FROM aptrexam.question_master where object_id = %s ;"
    vars = eid,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    j = 0
    qdt = {}
    for dt in data[0]:
        if cols[j] == 'answer':
            dt = list(dt)
        qdt[cols[j]] = dt

        j += 1
    return(qdt)


def get_master(id, tbname):
    if id == None:
        return('')
    cursor = connections['aptrexam_db'].cursor()
    query = "select  " + tbname + \
        "_name from aptrexam." + tbname + "_master where " + tbname + "_id = %s ;"
    vars = str(id),
    cursor.execute(query, vars)
    data = cursor.fetchall()
    dt = ''
    if len(data) > 0:
        dt = data[0][0]
    return(dt)


def user_cols():
    cols = ['user_name', 'designation_id', 'mail_id',
            'comp_id', 'mobile_num', 'user_paswd', 'user_id', 'role_id', 'exam_id']

    return(cols)





def send_sms(msg, mob):
    resp = 1
    try:
       response = requests.post(
            'https://rtservice.aptransco.co.in/sendSMS', data={"mobileno": mob, "message": msg},verify = False)
    except:
        print('New request failed')
        resp = 0
    if resp == 1:
        print("New")
    else:
        try:
            response = requests.post( 'http://203.153.46.113:3036/aptwsdispatcher/apt/sendSMS', data={"mobileno": mob, "message": msg},timeout = 1)
            
        except:
            print("Old")

    return("success")


def check_uid(id):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT  user_name FROM aptrexam.puser_master where user_id = %s; "
    vars = id,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    dt = True
    if len(data) > 0:
        dt = False
    return(dt)


def check_us_ex(uid, exm_id):
    cursor = connections['aptrexam_db'].cursor()
    tbnm = 'exam_puser'

    query = "SELECT status FROM aptrexam." + tbnm + \
        "  where user_id = %s and exam_id = %s; "
    vars = (uid, exm_id)
    cursor.execute(query, vars)
    data = cursor.fetchall()

    return(data)


def user_save(dt, exm_id, role):
    passwd = ''
    uid = dt['comp_id'] + "0"+dt['user_id']
    if dt['comp_id'] ==  '1':
        athmsg = get_ath(dt['user_id'],'1234')
        if athmsg['message'] == 'Invalid User Id':
            return('invalid APTRANSCO user ID- not saved')
    clear_oth_exm(uid)
    if (check_uid(uid)):

        cursor = connections['aptrexam_db'].cursor()
        cols = user_cols()
        if role != '0':
            dt['role_id'] = role
        col_s = ''
        col_v = ''
        vars = []
        passwd = create_pass(2, 2, 4, 2)
        for col in cols:
            col_s += col + ' , '
            col_v += '%s' + ' , '

            for coldt in dt:

                if coldt == col:
                    dtt = dt[col]
                    if col == 'user_id':
                        uid = dt['comp_id'] + "0" + dtt
                        dtt = uid
                    vars.append(dtt)
            if col == 'user_paswd':
                vars.append(passwd)
            if col == 'exam_id':
                vars.append(exm_id)

        col_s += 'status'
        col_v += ' 1'
        col_s += ', pass_type '
        col_v += ', 0 '

        query = "INSERT INTO aptrexam.puser_master ( " + \
            col_s + " ) VALUES( " + col_v + " );"
        cursor.execute(query, vars)

        save_resp = 'User Created '
        if exm_id != 0:
            save_resp += ' & record saved'
            create_uex(uid, exm_id)
    else:
        save_resp = "User Exists "
        passwd = get_pass(uid)
        update_us_rl(dt,role,uid)
        uexsts = check_us_ex(uid, exm_id)
        if len(uexsts) > 0:
            if uexsts[0][0] == '1':
                save_resp += ' & record exist'
            else:
                save_resp += ' & status changed'
                update_uexsts(uid, exm_id, 1)
        else:
            save_resp += ' & record saved'
            create_uex(uid, exm_id)
    msg = "UID " + uid + ' Pass:'+ passwd
    lmsg = "pyapps.aptransco.co.in/exam"
    #if uid[:2] != '10':
    send_sms(msg, dt['mobile_num'])
    send_sms(lmsg, dt['mobile_num'])
    return(save_resp)


def update_us_rl(dt,role,uid):
    dtt = get_user_data(uid)
    if dtt['role_id'] != role:
        id = get_id_uid(uid)
        edit_user(dt,id,role)
    return()


def get_id_uid(uid):
    cursor = connections['aptrexam_db'].cursor()
    query = 'SELECT object_id FROM aptrexam.puser_master where user_id = %s;'
    vars = uid,
    cursor.execute(query,vars)
    data = cursor.fetchall()
    dt = 1
    if len(data)>0:
        dt = data[0][0]
    return (dt)


def edit_user(dt, id, role):
    cursor = connections['aptrexam_db'].cursor()
    cols = user_cols()
    col_s = ''
    cols.remove('exam_id')
    cols.remove('user_paswd')
    cols.remove('user_id')
    vars = []
    if role != '0':
        dt['role_id'] = role
    for col in cols:
        col_s += col + ' = ' + '%s' + ' , '

        for coldt in dt:
            if coldt == col:
                #print(col, dt[col])
                vars.append(dt[col])

    col_s += "status = '1'"

    vars.append(id)

    query = " UPDATE aptrexam.puser_master SET " + col_s + " WHERE object_id= %s;"
    cursor.execute(query, vars)
    #print(query, vars)
    return(1)


def get_pass(uid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT  user_paswd FROM aptrexam.puser_master where user_id = %s;"
    vars = uid,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    passwd = ''
    if len(data) > 0:
        passwd = data[0][0]
    return(passwd)


def update_uexsts(uid, eid, sts):
    cursor = connections['aptrexam_db'].cursor()
    tbnm = 'exam_puser'

    query = " UPDATE aptrexam." + tbnm + \
        " SET  status= %s WHERE user_id = %s and exam_id = %s;"
    vars = (str(sts), uid, str(eid))
    cursor.execute(query, vars)
    query = "UPDATE aptrexam.puser_master SET status='1',  pass_type='0' WHERE user_id = %s;"
    vars = uid,
    cursor.execute(query,vars)
    return(1)


def clear_oth_exm(uid):
    cursor = connections['aptrexam_db'].cursor()
    tbnm = 'exam_puser'

    query = " UPDATE aptrexam." + tbnm + \
        " SET  status= '2' WHERE user_id = %s;"
    vars = uid,
    cursor.execute(query, vars)

    return(1)


def create_uex(uid, eid):
    cursor = connections['aptrexam_db'].cursor()
    tbnm = 'exam_puser'

    query = "INSERT INTO aptrexam." + tbnm + \
        " (exam_id, user_id, status,submit) VALUES(%s, %s, '1','0');"
    vars = (eid, uid)
    cursor.execute(query, vars)
    return(1)




def check_user(dt):
    cursor = connections['aptrexam_db'].cursor()
    uid = dt['userid']
    query = "select user_paswd, role_id, pass_type from  aptrexam.puser_master where status = '1' and user_id = %s "
    vars = uid,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    resp = {}
    resp['msg'] = 'Credentials invalid'
    #print(data)
    if len(data) > 0:
        resp['uid'] = uid
        if uid[:2] == '10':

            ath =  get_ath(uid[2:], dt['passwd'])
            if str(ath['status']) == '200':
                    if ath['message'] == 'credentials valid':
                    #if data[0][0] == dt['passwd']:
                        if ath['Verify_type'] == 'regular':
                            resp['msg'] = 'ok'
                            resp['role'] = data[0][1]
                        else:
                            resp['msg'] = 'temp'
            else:
                resp['msg'] = 'sorry Try after Some time' 
        else:
            if data[0][0] == dt['passwd']:
                resp['msg'] = 'temp'
                if data[0][2] is not None:
                    if data[0][2] == '1':
                        resp['msg'] = 'ok'
                        resp['role'] = data[0][1]
                
   
     
    return(resp)


def get_users_data():
    cursor = connections['aptrexam_db'].cursor()
    cols = user_cols()
    col_s = ''
    for col in cols:
        col_s += col + ', '
    col_s = col_s[:-2]
    query = "SELECT object_id, " + col_s + \
        " FROM aptrexam.puser_master where status = '1';"

    cursor.execute(query)
    data = cursor.fetchall()
    qdt = []
    j = 1
    for dt in data:
        qtd = {}

        qtd['sno'] = j
        k = 1
        for col in cols:
            dtt = dt[k]
            if col == 'designation_id':
                dtt = get_master(dt[k], 'desgn')
            if col == 'comp_id':
                dtt = get_master(dt[k], 'comp')

            qtd[col] = dtt
            k += 1
        qtd['ed_id'] = 'e' + str(dt[0])
        qtd['del_id'] = 'x' + str(dt[0])
        j += 1
        qdt.append(qtd)
    return(qdt)


def get_ex_udt(eid, role):
    cursor = connections['aptrexam_db'].cursor()
    cols = user_cols()
    col_s = ''
    for col in cols:
        col_s += 'pu.'+col + ', '
    col_s = col_s[:-2]
    query = "SELECT  pu.object_id, " + col_s + \
        " FROM aptrexam.exam_puser as e INNER JOIN aptrexam.puser_master as pu ON e.user_id = pu.user_id where e.exam_id = %s and pu.role_id = %s and pu.status = '1';"
    vars = (str(eid), role)

    cursor.execute(query, vars)
    data = cursor.fetchall()
    qdt = []
    j = 1
    for dt in data:
        qtd = {}

        qtd['sno'] = j
        k = 1
        for col in cols:
            dtt = dt[k]
            if col == 'designation_id':
                dtt = get_master(dt[k], 'desgn')
            if col == 'comp_id':
                dtt = get_master(dt[k], 'comp')

            qtd[col] = dtt
            k += 1
        qtd['ed_id'] = 'e' + str(dt[0])
        qtd['del_id'] = 'x' + str(dt[0])
        j += 1
        qdt.append(qtd)
    return(qdt)


def del_user(id):
    cursor = connections['aptrexam_db'].cursor()
    query = "UPDATE aptrexam.puser_master SET  status='0' WHERE object_id= %s;"
    vars = id,
    cursor.execute(query, vars)
    return(1)


def get_dt_user(id):
    cursor = connections['aptrexam_db'].cursor()
    idd = int(id)
    cols = user_cols()
    col_s = ''
    for col in cols:
        col_s += col + ', '
    col_s = col_s[:-2]
    query = "SELECT  " + col_s + \
        " FROM aptrexam.puser_master where object_id = %s ;"
    vars = id,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    j = 0
    qdt = {}
    # print(data)
    for dt in data[0]:
        if cols[j] == 'user_id':
            dt = dt[2:]
        qdt[cols[j]] = dt

        j += 1
    return(qdt)


def get_user_data(id):
    cursor = connections['aptrexam_db'].cursor()
    cols = user_cols()

    col_s = ''
    for col in cols:
        col_s += col + ', '
    col_s = col_s[:-2]
    query = "SELECT  " + col_s + \
        " FROM aptrexam.puser_master where user_id = %s ;"
    vars = id,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    j = 0
    qdt = {}
    
    if len(data) > 0:
        for dt in data[0]:
            dtt = dt
            if cols[j] == 'designation_id':
                dtt = get_master(dt, 'desgn')
            if cols[j] == 'exam_id':
                dtt = get_master(dt, 'exam')

            qdt[cols[j]] = dtt

            j += 1
    query = "select exam_id from aptrexam.exam_puser where user_id = %s and status = '1';"
    vars = id,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    exm_id = ''
    
    if len(data) > 0:
        exm_id = data[0][0]
    qdt['exm_id'] = exm_id
    
    return(qdt)


def exdt():
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT  exam_id, exam_name, exam_type_id, quest_number, subject_wise_qus, mandtry_qus, from_time, to_time, recd_insertd_date, exam_date, ptcpants_number, faculty_number FROM aptrexam.exam_master;"

    cursor.execute(query)
    data = cursor.fetchall()
    #ddt = [('', 'Select Case Type')]

    return (data)


def get_ex_pus(exid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT count(object_id) FROM aptrexam.exam_puser where exam_id = %s;"
    vars = str(exid),
    cursor.execute(query, vars)
    data = cursor.fetchall()
    return(data[0][0])


def get_ex_fus(exid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT count(object_id) FROM aptrexam.exam_fstaff where exam_id = %s;"
    vars = str(exid),
    cursor.execute(query, vars)
    data = cursor.fetchall()
    return(data[0][0])


def get_qcount(extid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT count(object_id) FROM aptrexam.question_master where quest_module_id = %s and status = '1';"
    vars = str(extid),
    cursor.execute(query, vars)
    data = cursor.fetchall()
    return(data[0][0])


def get_dbd_dt(tp):

    exms = exdt()
    edt = []
    for exm in exms:
        etd = {}
        if tp == 'p':
            etd['cnt'] = get_ex_pus(exm[0])
        if tp == 'f':
            etd['cnt'] = get_ex_fus(exm[0])
        etd['name'] = exm[1]
        col = 10
        if tp == 'f':
            col = 11
        etd['t_expu'] = exm[col]
        etd['ex_add'] = tp + 'a' + str(exm[0])
        etd['ex_edit'] = tp + 'e' + str(exm[0])
        edt.append(etd)
    # print(edt)

    return(edt)


def get_dbd_qdt():
    exm_tp = chq('quest_module')
    edt = []
    for exm in exm_tp:
        etd = {}
        etd['cnt'] = get_qcount(exm[0])
        etd['name'] = exm[1]
        etd['ex_add'] = 'qa' + str(exm[0])
        etd['ex_edit'] = 'qe' + str(exm[0])
        edt.append(etd)
    # print(edt)

    return(edt)


def get_uex_data(eid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT object_id,  user_id  FROM aptrexam.exam_puser where exam_id = %s and status = '1';"
    vars = str(eid),
    cursor.execute(query, vars)
    data = cursor.fetchall()
    udt = []
    j = 1
    for dt in data:
        utd = {}
        u_data = get_user_data(dt[1])
        utd['user_name'] = u_data['user_name']
        utd['designation_id'] = u_data['designation_id']
        utd['mobile_num'] = u_data['mobile_num']
        utd['ed_id'] = 'e' + str(dt[0])
        utd['del_id'] = 'x' + str(dt[0])
        utd['user_id'] = u_data['user_id']
        utd['comp_id'] = get_master(u_data['comp_id'], 'comp')
        utd['sno'] = str(j)
        utd['mail_id'] = u_data['mail_id']
        j += 1
        udt.append(utd)
    return(udt)


def del_uex(id):
    cursor = connections['aptrexam_db'].cursor()
    query = "UPDATE aptrexam.exam_puser SET  status='0' WHERE object_id= %s;"
    vars = id,
    cursor.execute(query, vars)
    return(1)


def get_qex_data(eid, uid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT quest_id FROM aptrexam.exam_quest where exam_id = %s;"
    vars = eid,
    cursor.execute(query, vars)
    data = cursor.fetchall()

    qdt = []
    j = 1
    btt = get_ans(eid, uid)
    btk = btt.split(',')
    dat = []

    for dt in data:
        dat.append(dt[0])

    query = "select quest_seq from aptrexam.exam_puser where user_id = %s and exam_id = %s;"
    vars = uid, eid
    cursor.execute(query, vars)
    seqdata = cursor.fetchall()
    seq_str = []
    if len(seqdata) > 0:
        if seqdata[0][0] is not None:

            seq_str = seqdata[0][0].split(',')

    if len(seq_str) > 0:

        dat = rearrange(dat, seq_str)
    # print(dat)
    for qid in dat:

        qtd = get_qdata('', qid)
        # print(qtd)
        for bt in btk:
            if bt[1:] == qid:
                ckb = 'ck' + bt[0]
                qtd[0][ckb] = 'checked'

        qtd[0]['sno'] = str(j)

        qdt.append(qtd[0])
        j += 1
    # qdt = jumbl_q(qdt,eid,uid)

    return(qdt)


def rearrange(data, seq):
    dt = []

    for sq in seq:
        sq = int(sq)
        dt.append(data[sq])
    return(dt)


def l_str(btk):
    btt = ''
    for bt in btk:
        k = 0
        if len(bt) > 4:
            if bt[:4] == 'csrf':
                k = 1
        if k == 0:
            btt += bt + ','
    btt = btt[:-1]
    return(btt)


def get_ans(eid, uid):
    cursor = connections['aptrexam_db'].cursor()
    query = "select answer from aptrexam.exam_puser WHERE user_id = %s and exam_id = %s;"
    vars = (uid, eid)
    cursor.execute(query, vars)
    data = cursor.fetchall()
    dt = 'zz'
    if len(data) > 0:
        dt = data[0][0]
        if dt is None:
            dt = 'zz'
    return(dt)


def save_ans(eid, uid, btk):
    cursor = connections['aptrexam_db'].cursor()
    query = " UPDATE aptrexam.exam_puser SET answer= %s WHERE user_id = %s and exam_id = %s;"
    btk = l_str(btk)
    vars = (btk, uid, eid)
    cursor.execute(query, vars)
    return(1)


def get_qtarg(eid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT quest_number FROM aptrexam.exam_master where exam_id = %s;"
    vars = eid,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    #print(data, eid)
    #ql = 4
    ql = 0
    if len(data) > 0:
        if data[0][0] is not None:
            ql = int(data[0][0])
    return(ql)


def save_log(eid, uid):
    cursor = connections['aptrexam_db'].cursor()
    
    datet = datetime.datetime.now()
    query = " UPDATE aptrexam.exam_puser SET last_login = %s  WHERE user_id = %s and exam_id = %s;"
    vars = (datet, uid, eid)
    cursor.execute(query, vars)
    #print(seqlist, query, vars)
    return(1)

def set_seq(eid):
    cursor = connections['aptrexam_db'].cursor()
    query = "select user_id from aptrexam.exam_puser WHERE  exam_id = %s;"
    vars = str(eid),
    cursor.execute(query, vars)
    data = cursor.fetchall()
    ql = get_qtarg(eid)
    query = " UPDATE aptrexam.exam_puser SET  quest_seq=%s  WHERE user_id = %s and exam_id = %s;"
    for uid in data:
        seqlist = random.sample(range(ql), ql)
        seq_str = ''
        for no in seqlist:
            seq_str += str(no) + ','
        seq_str = seq_str[:-1]
        
        vars = (seq_str, uid[0], eid)
        cursor.execute(query, vars)
    return(1)

def get_datetm(eid, ft):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT from_time, to_time,  exam_date FROM aptrexam.exam_master where exam_id = %s;"
    vars = eid,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    # print((query, vars))
    # print(data)
    tmstr = "00:00:00"
    if len(data) > 0:
        ftime = data[0][0]
        ttime = data[0][1] 
        dates = data[0][2]

        datedt = dates.split('-')
        yr = int(datedt[0])
        mnt = int(datedt[1])
        d = int(datedt[2])
        month_str = calendar.month_abbr[mnt]

        #tmstr = "Sep 29, 2022 h:m:00"
        tmstr = month_str + " " + datedt[2] + ", " + datedt[0] + " h:m:00"
        #print(tmstr, tmstr1)
        if ft == 'f':
            tm = ftime.split(':')
        if ft == 't':
            tm = ttime.split(':')

        tmstr = tmstr.replace('h', tm[0])
        tmstr = tmstr.replace('m', tm[1])

    return(tmstr)


def get_exm_sts(eid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT from_time, to_time,  exam_date FROM aptrexam.exam_master where exam_id = %s;"
    vars = eid,
    cursor.execute(query, vars)
    data = cursor.fetchall()

    times = data[0][0]
    timee = data[0][1]
    dates = data[0][2]

    datedt = dates.split('-')
    yr = int(datedt[0])
    mnt = int(datedt[1])
    d = int(datedt[2])

    timedt = times.split(':')
    mn = int(timedt[1])
    hr = int(timedt[0])
    timedte = timee.split(':')
    mne = int(timedte[1])
    hre = int(timedte[0])

    date1 = datetime.datetime.now()
    # print(date1)
    date1 -= timedelta(hours=5)
    # print(date1)
    date1 += timedelta(hours=5)
    date_st = datetime.datetime(
        year=yr, month=mnt, day=d, hour=hr, minute=mn)
    date_end = datetime.datetime(
        year=yr, month=mnt, day=d, hour=hre, minute=mne)
    # print(date_end)
    intime = 0
    if date1 > date_st:
        intime = 1
    if date1 > date_end:

        intime = 0
    # print(intime)
    return(intime)


def get_exm_rsts(eid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT from_time, to_time,  exam_date FROM aptrexam.exam_master where exam_id = %s;"
    vars = eid,
    cursor.execute(query, vars)
    data = cursor.fetchall()

    times = data[0][0]
    timee = data[0][1]
    dates = data[0][2]

    datedt = dates.split('-')
    yr = int(datedt[0])
    mnt = int(datedt[1])
    d = int(datedt[2])

    timedt = times.split(':')
    mn = int(timedt[1])
    hr = int(timedt[0])
    timedte = timee.split(':')
    mne = int(timedte[1])
    hre = int(timedte[0])
    if hre > 23:
        return(1)
    date1 = datetime.datetime.now()
    #print(timedte, hre)
    date1 -= timedelta(hours=5)
    # print(date1)
    date1 += timedelta(hours=5)
    date_st = datetime.datetime(
        year=yr, month=mnt, day=d, hour=hr, minute=mn)
    date_end = datetime.datetime(
        year=yr, month=mnt, day=d, hour=hre, minute=mne)
    # print(date_end)
    intime = 0

    if date1 > date_end:

        intime = 1
    # print(intime)
    return(intime)


def send_result(uid, eid):
    cursor = connections['aptrexam_db'].cursor()
    query = "select answer from aptrexam.exam_puser WHERE user_id = %s and exam_id = %s;"
    vars = (uid, eid)
    cursor.execute(query, vars)
    adata = cursor.fetchall()
    atmpt = 0
    if len(adata) > 0:
        if adata[0][0] is not None:
            if len(adata[0][0]) > 0:
                atmpt = 1
    if atmpt == 1:
        astr = adata[0][0]
        astrl = astr.split(',')
        query = "SELECT e.quest_id , q.answer FROM aptrexam.exam_quest as e INNER JOIN aptrexam.question_master as q ON e.quest_id = CAST(q.object_id AS CHAR(5)) where e.exam_id = %s;"
        vars = str(eid),
        cursor.execute(query, vars)
        qadata = cursor.fetchall()
        result = 0
        attmpt = 0
        for qas in qadata:
            mult = 0
            res = 0
            attm = 0
            for astrls in astrl:
                if astrls[1:] == qas[0]:
                    attm = 1
                    mult += 1
                    if astrls[0].upper() == qas[1].upper():
                        res = 1
                        #print(qas[0], astrls[0], qas[1])

            if mult == 1:
                result += res
            attmpt += attm
        #print(result, attmpt)
        udt = get_user_data(uid)
        mssg = "exam Result " + str(result) + " /25"
        #send_sms(mssg, udt['mobile_num'])
    query = "UPDATE aptrexam.exam_puser SET  submit='1' WHERE user_id = %s and exam_id = %s ;"
    vars = (uid, eid)
    cursor.execute(query, vars)

    return(1)


def send_pdf_res(exm_id, exm_name, rsdt):
    dirtr =os.path.abspath(os.path.dirname(__file__)) +  '/static' + '/'
      
    #print(dirtr)
    
    
    packet = io.BytesIO()
    c = canvas.Canvas(packet)
    exm_ftm = get_datetm(exm_id, 't')
    xm = 595.27
    ym = 841.89
    l_mar = 10
    yl = 77
    k = 0
    ysi = 120
    thi = ysi + 82
    l = 0
    page_ros = 32
    for rdt in rsdt:
        kn = k % page_ros
        if kn == 0:
            if k > 0:
                c.showPage()
            image = dirtr + 'img/iconLogo/multi-color-logo.png'
            c.drawImage(image, 75, ym-63, width=33,
                        height=33, mask='auto')
            c.setFont("Times-Roman", 20)
            c.drawString(
                115, ym-50, "Transmission Corporation Andhra Pradesh Limited")
            c.setFont("Times-Roman", 10)
            c.drawString(
                230, ym-62, "(An ISO 9001:2008 Certified Company)")
            c.setFont("Times-Roman", 12)
            c.drawString(
                117, ym-75, "Chief Engineer, Power Research & Training Institute, Simhachalam, Visakhapatnam")
            et = "Examination Name :"
            ys = ysi
            c.drawString(30, ym-ys, et)
            c.drawString(40 + (6 * len(et)), ym-ys, exm_name)
            ys += 15
            et = "Examination Date :"
            c.drawString(30, ym-ys, et)
            c.drawString(40 + (6 * len(et)), ym-ys, exm_ftm)
            ys += 30
            c.line(l_mar,  ym-ys, xm-l_mar, ym-ys)
            ys += 1
            c.line(l_mar,  ym-ys, xm-l_mar, ym-ys)
            # c.line(l_mar, ym-ys, l_mar, yl)
            # c.line(l_mar+1, ym-ys, l_mar+1, yl)
            # c.line(xm-l_mar, ym-ys, xm-l_mar, yl)
            # c.line(xm-l_mar+1, ym-ys, xm-l_mar+1, yl)
            # xmid = 65 - 2
            # c.line(xmid, ym-ys, xmid, yl)
            # xmid = (90+(6 * 7)) - 7
            # c.line(xmid, ym-ys, xmid, yl)
            # xmid = (125+(6 * 15)) - 7
            # c.line(xmid, ym-ys, xmid, yl)
            # xmid = xm-83
            # c.line(xmid, ym-ys, xmid, yl)
            et = "Sno"
            ys += 15
            c.drawString(30, ym-ys, et)
            et = "ID Number"
            c.drawString(65, ym-ys, et)

            et = "Company"
            c.drawString(90+(6 * len(et)), ym-ys, et)

            et = "Name"
            c.drawString(125+(6 * 15), ym-ys, et)

            et = "Result"
            c.drawString(xm-80, ym-ys, et)
            ys += 5
            c.line(l_mar,  ym-ys, xm-l_mar, ym-ys)

            l = 0
        th = thi + l * 18
        th1 = th + 5
        c.setFont("Times-Roman", 11)
        c.line(l_mar,  ym-th1, xm-l_mar, ym-th1)
        c.drawString(30, ym-th, rdt['sno'])

        c.drawString(65, ym-th, rdt['uid'])

        c.drawString(85+(6 * 7), ym-th, rdt['comp_id'])
        et = rdt['user_name']
        et = capital_fl(et)
        c.drawString(125+(6 * 15), ym-th, et)
        c.setFont("Times-Roman", 8)
        ett = rdt['designation_id']
        ett = capital_fl(ett)
        xmar = 0
        if len(et) < 35:
            xmar = 10
        c.drawString(215+xmar+(5.1 * len(et)), ym-th, ett)
        c.setFont("Times-Roman", 11)
        et = str(rdt['res'])
        c.drawString(xm-80, ym-th, et)
        k += 1
        l += 1
    for i in range(page_ros - l):
        th = thi + (l+i) * 18
        th1 = th + 5
        c.line(l_mar,  ym-th1, xm-l_mar, ym-th1)

    c.save()
    packet.seek(io.SEEK_SET)
    return(packet)

    # return True on success and False on errors


def capital_fl(name):
    name = name.lower()
    name = name.replace('.', ' ')
    names = name.split(' ')
    rname = ''
    for n in names:
        rname += n.capitalize() + ' '
    return(rname)


def get_submtd_sts(uid, eid):
    cursor = connections['aptrexam_db'].cursor()
    query = "select submit from aptrexam.exam_puser WHERE user_id = %s and exam_id = %s;"
    vars = (uid, eid)
    cursor.execute(query, vars)
    data = cursor.fetchall()
    #print(query, vars)
    sts = False
    if len(data) > 0:
        if data[0][0] is not None:
            if data[0][0] == '0':
                sts = True
    return(sts)


def get_exm_data():
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT exam_name,   from_time, to_time,  exam_date, quest_number, pass_mark, exam_id, publ_sts FROM aptrexam.exam_master order by exam_date desc;"
    cursor.execute(query)
    data = cursor.fetchall()
    edt = []
    j = 1
    tday = datetime.datetime.now() - timedelta(days=1)

    for dt in data:
        etd = {}
        etd['sno'] = j
        etd['enm'] = dt[0]
        etd['ftm'] = dt[1]
        etd['ttm'] = dt[2]
        datedt = dt[3].split('-')
        yr = int(datedt[0])
        mnt = int(datedt[1])
        d = int(datedt[2])
        month_str = calendar.month_abbr[mnt]

        exm_date = datetime.datetime(yr, mnt, d)
        compl = 1
        if dt[7] is not None:
            if dt[7] == '1':
        
            # print(exm_date)
                compl = 0
        etd['compl'] = compl
        #tmstr = "Sep 29, 2022 h:m:00"
        tmstr = datedt[2] + "  " + month_str + ", " + datedt[0]
        etd['dat'] = tmstr
        etd['qno'] = dt[4]
        etd['pmk'] = dt[5]
        etd['eid'] = dt[6]
        # exmdate =  datetime.strptime(dt[3], "%Y-%m-%d")
        # if((exmdate <= tday ) and (compl == 1)):
        #     continue
        edt.append(etd)
        j += 1
    return(edt)


def get_exam_cont():
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT   exam_date FROM aptrexam.exam_master "
    cursor.execute(query)
    data = cursor.fetchall()
    cm_cnt = cmpl_cnt = 0
    t_cnt = len(data)
    cday = datetime.datetime.now()
    cmont = cday.strftime("%m")
    cmont = int(cmont)
    tday = datetime.datetime.now() - timedelta(days=1)
    for dt in data:
        datedt = dt[0].split('-')
        yr = int(datedt[0])
        mnt = int(datedt[1])
        d = int(datedt[2])

        exm_date = datetime.datetime(yr, mnt, d)
        if cmont == mnt:
            cm_cnt += 1
        if (exm_date > tday):
            # print(exm_date)
            cmpl_cnt += 1
    ex_cnt = {}
    cmpl_cnt = t_cnt - cmpl_cnt
    ex_cnt['cm_cnt'] = cm_cnt
    ex_cnt['pl_cnt'] = t_cnt - cmpl_cnt
    ex_cnt['cmpl_cnt'] = cmpl_cnt
    ex_cnt['t_cnt'] = t_cnt
    return(ex_cnt)


def get_exdata_id(eid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT exam_name,   from_time, to_time,  exam_date, quest_number, pass_mark  FROM aptrexam.exam_master where exam_id = %s;"
    vars = str(eid),
    cursor.execute(query, vars)
    data = cursor.fetchall()
    edt = {}
    # print(data)
    for dt in data:
        edt['exam_name'] = dt[0]

        edt['quest_number'] = dt[4]
        frtm_l = dt[1].split(':')
        frtm_ll = []
        for frtm_ls in frtm_l:
            frtm_ll.append(int(frtm_ls))
        frtm = time(frtm_ll[0], frtm_ll[1])
        ttm_l = dt[2].split(':')
        ttm_ll = []
        for ttm_ls in ttm_l:
            ttm_ll.append(int(ttm_ls))
        ad_m = 0
        sb_h = 0
        if ttm_ll[1] < frtm_ll[1]:
            ad_m = 60
            sb_h = 1
        ttm_dm = ttm_ll[1] + ad_m - frtm_ll[1]
        ttm_dh = ttm_ll[0] - frtm_ll[0] - sb_h

        edt['from_time'] = frtm
        edt['dur_h'] = ttm_dh
        edt['dur_m'] = ttm_dm
        edt['exam_date'] = dt[3]
        edt['pass_mark'] = dt[5]
    return(edt)


def save_exm(dt):
    cursor = connections['aptrexam_db'].cursor()

    frt = dt['from_time']
    tm = frt.minute + int(dt['dur_m'])
    tthr = 0
    if tm > 59:
        tthr = 1
        tm -= 60
    tm_min = str(tm)
    #print(tm_min, 'werwerw')
    if len(tm_min) == 1:
        tm_min = '0'+tm_min
    thr = frt.hour + int(dt['dur_h']) + tthr
    if thr > 23:
        thr = 23
    ttm = str(thr) + ':' + tm_min

    query = "INSERT INTO aptrexam.exam_master (exam_id,exam_name,  quest_number, from_time, to_time,  exam_date) VALUES('0',%s,%s,%s,%s,%s);"
    vars = (dt['exam_name'], dt['quest_number'],
            dt['from_time'], ttm, dt['exam_date'])
    cursor.execute(query, vars)
    #print(query, vars)
    query = "select object_id from aptrexam.exam_master where exam_id = '0';"
    cursor.execute(query)
    data = cursor.fetchall()
    query = "UPDATE aptrexam.exam_master SET exam_id=%s WHERE object_id= %s"
    vars = (data[0][0], data[0][0])
    cursor.execute(query, vars)

    return(1)


def update_exm(dt, eid):
    cursor = connections['aptrexam_db'].cursor()
    frt = dt['from_time']
    tm = frt.minute + int(dt['dur_m'])
    tthr = 0
    if tm > 59:
        tthr = 1
        tm -= 60
    tm_min = str(tm)
    #print(tm_min, 'werwerw')
    if len(tm_min) == 1:
        tm_min = '0'+tm_min
    thr = frt.hour + int(dt['dur_h']) + tthr
    if thr > 23 :
        thr = 23
    ttm = str(thr) + ':'+tm_min
    query = "UPDATE aptrexam.exam_master SET  exam_name=%s,  quest_number=%s, from_time=%s, to_time=%s, exam_date=%s, status='1' WHERE exam_id = %s;"
    vars = (dt['exam_name'], dt['quest_number'],
            dt['from_time'], ttm, dt['exam_date'], eid)
    cursor.execute(query, vars)
    return(1)


def get_count_exuser(eid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT e.user_id , pu.role_id FROM aptrexam.exam_puser as e INNER JOIN aptrexam.puser_master as pu ON e.user_id = pu.user_id where e.exam_id = %s and pu.status = '1';"
    vars = str(eid),

    cursor.execute(query, vars)
    data = cursor.fetchall()

    pu = fu = nu = 0
    for dt in data:
        if dt[1] == '1':
            pu += 1
        if dt[1] == '4':
            fu += 1
        if dt[1] == '2':
            nu += 1
    exudt = [pu, fu, nu]
    return(exudt)


def get_count_exq(eid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT  pu.quest_module_id FROM aptrexam.exam_quest as e INNER JOIN aptrexam.question_master as pu ON e.quest_id = CAST(pu.object_id  AS CHAR(5))   where e.exam_id = %s;"
    vars = str(eid),

    cursor.execute(query, vars)
    data = cursor.fetchall()
    qc = len(data)
    dtt = []
    for dt in data:
        dtt.append(dt)
    dts = set(dtt)
    qbc = len(dts)
    exqdt = [qc, qbc]
    return(exqdt)


def get_exam_view():
    edt = get_exm_data()
    exdt = []

    for extd in edt:
        eid = extd['eid']
        ex_userdt = get_count_exuser(eid)
        ex_exqdt = get_count_exq(eid)
        #print(ex_userdt, ex_exqdt)
        extd['expu'] = ex_userdt[0]
        extd['exqs'] = ex_exqdt[0]
        extd['exmo'] = ex_exqdt[1]
        extd['exfc'] = ex_userdt[1]
        extd['exnu'] = ex_userdt[2]
        if extd['compl'] == 1:
            extd['exe'] = 'ee' + eid
            extd['exs'] = 'ex' + eid
            extd['pua'] = 'pa' + eid
            extd['fca'] = 'fa' + eid
            extd['noa'] = 'na' + eid
            extd['moa'] = 'ma' + eid
        is_exm_time_cmp = get_exm_rsts(eid)
        if is_exm_time_cmp == 1:
            extd['rsv'] = 'rv' + eid
        exdt.append(extd)
    return(exdt)


def get_modl_data():
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT distinct ( quest_module_id ) FROM aptrexam.question_master;"
    cursor.execute(query)
    mdata = cursor.fetchall()
    mdt = []
    j = 1
    for dtm in mdata:

        query = "select subj_id, count(subj_id) FROM aptrexam.question_master  where quest_module_id = %s group by subj_id;"
        vars = dtm[0],
        cursor.execute(query, vars)
        sdata = cursor.fetchall()

        for dts in sdata:
            mtd = {}
            mtd['sno'] = str(j)
            mtd['mnm'] = get_master(dtm[0], 'quest_module')
            subj = get_master(dts[0], 'subject')
            mtd['subj'] = subj
            mtd['tq'] = dts[1]
            query = "select catrgy_id, count(catrgy_id) FROM aptrexam.question_master  where quest_module_id = %s and subj_id = %s  group by catrgy_id;"
            vars = dtm[0], dts[0]
            cursor.execute(query, vars)
            cdata = cursor.fetchall()
            for dtc in cdata:

                ctg = 'c' + dtc[0]
                mtd[ctg] = dtc[1]

            mdt.append(mtd)
            j += 1
    return(mdt)


def get_q_full(eid):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT count(object_id) FROM aptrexam.exam_quest where exam_id = %s;"
    vars = eid,
    cursor.execute(query, vars)
    qdata = cursor.fetchall()
    qcount = 0
    if len(qdata) > 0:
        qcount = qdata[0][0]
    query = "SELECT quest_number FROM aptrexam.exam_master where exam_id = %s;"
    vars = eid,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    exq_count = 0
    if len(data) > 0:
        exq_count = int(data[0][0])
    qfull = True
    if exq_count > 0:
        if exq_count > qcount:
            qfull = False
    return(qfull)


def getres(eid, adata):
    cursor = connections['aptrexam_db'].cursor()
    rtd = {}

    result = 0
    attmpt = 0
    logins = ''

    astr = adata[0][0]
    logins = adata[0][1]
    astrl = astr.split(',')
    query = "SELECT e.quest_id , q.answer FROM aptrexam.exam_quest as e INNER JOIN aptrexam.question_master as q ON e.quest_id = CAST(q.object_id AS CHAR(5)) where e.exam_id = %s;"
    vars = str(eid),
    cursor.execute(query, vars)
    qadata = cursor.fetchall()
    result = 0
    attmpt = 0
    for qas in qadata:
        mult = 0
        res = 0
        attm = 0
        for astrls in astrl:
            if astrls[1:] == qas[0]:
                attm = 1
                mult += 1
                qasmod = qas[1].replace('{', '')
                qasmod = qasmod.replace('}', '')

                if astrls[0].capitalize() == qasmod.capitalize():
                    res = 1
                #print(qas[0], astrls[0], qasmod)

        if mult == 1:
            result += res
        attmpt += attm

    #print(emp[2], result, attmpt)

    return(result)


def get_result(eid, uid, rid):
    cursor = connections['aptrexam_db'].cursor()
    rdt = []
    if rid == '1':
        query = "select answer,last_login from aptrexam.exam_puser WHERE user_id = %s and exam_id = %s;"
        vars = (uid, eid)
        cursor.execute(query, vars)
        adata = cursor.fetchall()
        atmpt = 0
        if len(adata) > 0:
            if adata[0][0] is not None:
                if len(adata[0][0]) > 0:
                    atmpt = 1
        rtd = {}
        rtd['uid'] = uid[2:]
        rtd['sno'] = '1'
        rudt = get_user_data(uid)

        for rud in rudt:
            dtt = rudt[rud]
            if rud == 'comp_id':
                dtt = get_master(dtt, 'comp')
            rtd[rud] = dtt
        if atmpt == 1:
            rtd['res'] = getres(eid, adata)
            rdt.append(rtd)

    else:

        query = "SELECT e.user_id FROM aptrexam.exam_puser as e INNER JOIN aptrexam.puser_master as pu ON e.user_id = pu.user_id where e.exam_id = %s ; "
        vars = str(eid),
        cursor.execute(query, vars)
        edata = cursor.fetchall()
        j = 1
        k = 1
        for emp in edata:
            rtd = {}
            userid = emp[0]
            query = "select answer,last_login from aptrexam.exam_puser WHERE user_id = %s and exam_id = %s;"
            vars = (userid, eid)
            cursor.execute(query, vars)
            adata = cursor.fetchall()
            atmpt = 0
            if len(adata) > 0:
                if adata[0][0] is not None:
                    if len(adata[0][0]) > 0:
                        atmpt = 1
            rtd['uid'] = userid[2:]
            rtd['sno'] = str(j)
            rudt = get_user_data(userid)
            # print(rudt)
            for rud in rudt:
                dtt = rudt[rud]
                if rud == 'comp_id':
                    dtt = get_master(dtt, 'comp')
                rtd[rud] = dtt
            if atmpt == 1:
                rtd['res'] = getres(eid, adata)
                k += 1
            else:
                rtd['res'] = '---'
            rtd['count'] = str(k)
            rdt.append(rtd)
            j += 1
    return(rdt)


def get_qbank():
    dt = chq('quest_module')
    qbdt = []
    j = 1
    for dtt in dt:
        qbtd = {}
        qbtd['sno'] = str(j)
        qbtd['id'] = dtt[0]
        qbtd['name'] = dtt[1]
        qbtd['cnt'] = get_qcount(dtt[0])

        qbtd['vwb'] = 'vb' + str(dtt[0])
        qbtd['adb'] = 'ab' + str(dtt[0])
        qbtd['edb'] = 'fm' + str(dtt[0])
        qbdt.append(qbtd)
        j += 1
    # print(qbdt)
    return(qbdt)


def get_qbank_cat(eid):
    dt = chq('quest_module')
    dt_c = chq('subject')
    cat_er = {'c': 'Complex', 'm': 'Medium', 'e': 'Easy', '': ''}
    # Sprint(dt_c)
    qbdt = []
    j = 1
    acnt = ccnt = mcnt = ecnt = 0
    for dtt in dt:
        for dtt_c in dt_c:
            qcount = get_aqcount(dtt[0], dtt_c[0], 'a')
            if qcount > 0:
                qbtd = {}
                qbtd['sno'] = str(j)
                qbtd['id'] = dtt[0]
                qbtd['name'] = dtt[1]
                qbtd['subj'] = dtt_c[1]
                qbtd['aqcnt'] = get_aqcount(dtt[0], dtt_c[0], 'a')
                qbtd['cqcnt'] = get_aqcount(dtt[0], dtt_c[0], 'c')
                qbtd['mqcnt'] = get_aqcount(dtt[0], dtt_c[0], 'm')
                qbtd['eqcnt'] = get_aqcount(dtt[0], dtt_c[0], 'e')

                qbtd['aqsel'] = get_aqsel(eid, dtt[0], dtt_c[0], 'a')
                qbtd['cqsel'] = get_aqsel(eid, dtt[0], dtt_c[0], 'c')
                qbtd['mqsel'] = get_aqsel(eid, dtt[0], dtt_c[0], 'm')
                qbtd['eqsel'] = get_aqsel(eid, dtt[0], dtt_c[0], 'e')

                acnt += qbtd['aqsel']
                ccnt += qbtd['cqsel']
                mcnt += qbtd['mqsel']
                ecnt += qbtd['eqsel']
                qbtd['save'] = 'sv' + str(dtt[0]) + '-'+str(dtt_c[0])
                qbtd['ci'] = 'ci' + str(dtt[0])+'-'+str(dtt_c[0])
                qbtd['mi'] = 'mi' + str(dtt[0])+'-'+str(dtt_c[0])
                qbtd['ei'] = 'ei' + str(dtt[0])+'-'+str(dtt_c[0])
                caterc = get_qselmsg(eid, dtt[0], dtt_c[0])
                qbtd['msg'] = cat_er[caterc]
                qbdt.append(qbtd)
                j += 1
    # print(qbdt)
    qbtd = {}
    qbtd['aqsel'] = acnt
    qbtd['cqsel'] = ccnt
    qbtd['mqsel'] = mcnt
    qbtd['eqsel'] = ecnt
    qbtd['name'] = 'total'
    qbdt.append(qbtd)
    return(qbdt)


def get_aqsel(eid, eqbid, subj, cat):
    cursor = connections['aptrexam_db'].cursor()
    query = " SELECT catg_json FROM aptrexam.exam_qbank where exam_id = %s and q_module_id = %s and subject_id = %s;"
    vars = (str(eid), str(eqbid), str(subj))
    cursor.execute(query, vars)
    data = cursor.fetchall()
    cnt = 0
    if (len(data) > 0):
        if data[0][0] is not None:
            cat_str = data[0][0]
            dt = cat_str.split(',')
            for dtt in dt:
                cat_d = dtt.split('-')
                if cat_d[1] == cat:
                    cnt = int(cat_d[0])
    return(cnt)


def get_qselmsg(eid, eqbid, subj):
    cursor = connections['aptrexam_db'].cursor()
    query = " SELECT err_cat FROM aptrexam.exam_qbank where exam_id = %s and q_module_id = %s and subject_id = %s;"
    vars = (str(eid), str(eqbid), str(subj))
    cursor.execute(query, vars)
    data = cursor.fetchall()
    msg = ''
    if (len(data) > 0):
        if (data[0][0] is not None):
            msg = data[0][0]
    return(msg)


def get_aqcount(extid, subj, cat):
    cursor = connections['aptrexam_db'].cursor()
    query = "SELECT catrgy_id FROM aptrexam.question_master where quest_module_id = %s and subj_id = %s and status = '1';"
    vars = (str(extid), str(subj))
    cursor.execute(query, vars)
    data = cursor.fetchall()
    cnt = 0
    if cat == 'a':
        cnt = len(data)
    if cat == 'c':
        for dt in data:
            if dt[0] == '1':
                cnt += 1
    if cat == 'm':
        for dt in data:
            if dt[0] == '2':
                cnt += 1
    if cat == 'e':
        for dt in data:
            if dt[0] == '3':
                cnt += 1

    return(cnt)


def chq_js(master):
    dt = chq(master)
    mdt = []
    for dtt in dt:
        mtd = {}
        mtd['id'] = dtt[0]
        mtd['name'] = dtt[1]
        mdt.append(mtd)
    return(mdt)


def save_sel(eid, qbid, qsel):
    cursor = connections['aptrexam_db'].cursor()
    query = " SELECT catg_json FROM aptrexam.exam_qbank where exam_id = %s and q_module_id = %s and subject_id = %s;"
    qbids = qbid.split('-')
    vars = (str(eid), qbids[0], qbids[1])
    cursor.execute(query, vars)
    data = cursor.fetchall()
    cats = ['c', 'm', 'e']

    dt = qsel.split(',')
    err_c = ''
    for cat in cats:
        for dtt in dt:
            cat_d = dtt.split('-')
            if cat_d[1] == cat:
                cntsel = int(cat_d[0])
                cntavl = get_aqcount(qbids[0], qbids[1], cat)
                if cntsel > int(cntavl):
                    err_c = cat
    if err_c == '':
        if (len(data) > 0):
            query = "UPDATE aptrexam.exam_qbank SET  catg_json= %s, err_cat = '' WHERE exam_id = %s and q_module_id = %s and subject_id = %s;"

        else:
            query = "INSERT INTO aptrexam.exam_qbank (catg_json, exam_id, q_module_id, subject_id,err_cat) VALUES(%s,%s,%s,%s,'');"
        vars = (qsel, str(eid), qbids[0], qbids[1])
        cursor.execute(query, vars)
    else:
        if (len(data) > 0):
            query = "UPDATE aptrexam.exam_qbank SET  err_cat= %s WHERE exam_id = %s and q_module_id = %s and subject_id = %s;"

        else:
            query = "INSERT INTO aptrexam.exam_qbank (err_cat, exam_id, q_module_id, subject_id) VALUES(%s,%s,%s,%s);"
        vars = (err_c, str(eid), qbids[0], qbids[1])
        cursor.execute(query, vars)


def pic_quest(qbnk, subj, cat, cnt):
    cursor = connections['aptrexam_db'].cursor()
    query = " SELECT object_id, mandt  FROM aptrexam.question_master where quest_module_id = %s and subj_id = %s and catrgy_id = %s and status = '1';"
    vars = (qbnk, subj, cat)
    cursor.execute(query, vars)
    data = cursor.fetchall()
    ql = []
    # print(data)
    qm = []
    qnm = []
    for dt in data:
        if dt[1] == True:
            qm.append(dt[0])
        else:
            qnm.append(dt[0])
    if len(qm) > cnt:
        qt = random.sample(qm, cnt)
        ql.extend(qt)
    else:
        ql.extend(qm)
    if len(qm) < cnt:
        d_cnt = cnt - len(qm)
        qt = random.sample(qnm, d_cnt)
        ql.extend(qt)
    # print(ql)
    return(ql)


def pub_qpaper(eid):
    cursor = connections['aptrexam_db'].cursor()
    query = " SELECT catg_json, q_module_id, subject_id FROM aptrexam.exam_qbank where exam_id = %s ;"

    vars = (str(eid),)
    cursor.execute(query, vars)
    data = cursor.fetchall()
    cats = {'c': '1', 'm': '2', 'e': '3'}
    qlist = []
    msg_q = ''
    for qsel in data:
        dt = qsel[0].split(',')
        err_c = ''
        for cat in cats:
            for dtt in dt:
                cat_d = dtt.split('-')
                if cat_d[1] == cat:
                    cntsel = int(cat_d[0])
                    if cntsel > 0:
                        #print(qsel[1], qsel[2], cats[cat], cntsel)
                        qpic = pic_quest(qsel[1], qsel[2], cats[cat], cntsel)
                        qlist.extend(qpic)
    query = "SELECT quest_id FROM aptrexam.exam_quest where exam_id = %s;"
    vars = eid,
    cursor.execute(query, vars)
    #print(query, vars)
    data = cursor.fetchall()
    if len(data) > 0:
        msgq = 'Previosly Published '
        # print(msgq)
    else:
        for qls in qlist:
            query = "INSERT INTO aptrexam.exam_quest (exam_id, quest_id ) VALUES(%s,%s);"

            vars = (eid, str(qls))
            #print(query, vars)
            cursor.execute(query, vars)
        msgq = "Published"
        query1 = " UPDATE aptrexam.exam_master SET  publ_sts='1' WHERE exam_id = %s;"
        vars = eid,
        cursor.execute(query1, vars)
        set_seq(eid)
    return(msgq)

def get_emexdt(uid):
    cursor = connections['aptrexam_db'].cursor()
    query = " SELECT exam_id FROM aptrexam.exam_puser where user_id = %s;"
    vars =  uid,
    cursor.execute(query, vars)
    #print(query, vars)
    data = cursor.fetchall()
    edt  = []
    sno = 1
    for dtt in data:
        exdt = get_exdata_id(dtt[0])
        etd = {}
        etd['sno'] = str(sno)
        sno += 1
        if len(exdt)>0:
            etd['enm'] =  exdt['exam_name']
            etd['edt'] =  exdt['exam_date']
        #print(get_result(dtt[0], uid, '1'))
        reslt = get_result(dtt[0], uid, '1')
        if len(reslt)> 0:
            res = reslt[0]
            
            etd['res'] = res['res']
        edt.append(etd)
    return(edt)

def send_cred(dt):
    cursor = connections['aptrexam_db'].cursor()
    query = "select user_paswd, role_id,mobile_num from  aptrexam.puser_master where status = '1' and user_id = %s "
    uid =  dt['userid']
    vars = uid,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    resp = {}
    resp['msg'] = 'please contact Admin'
    resp['typ'] = '0'
    if len(data) > 0:
        if uid[:2] == '10':
            gmsg = get_passwd(uid[2:])
            resp['msg'] = gmsg['message']
        else:
            npass =  create_pass(ul=1, ll=1, nl= 7, sl = 1)
            query = "UPDATE aptrexam.puser_master SET  user_paswd= %s,  pass_type='0' WHERE user_id = %s"
            vars = (npass,uid)
            cursor.execute(query, vars)
            resp['msg'] = 'Password Sent to Mobile Number: XXXXXX' + data[0][2][-4:] 
            resp['typ'] = '1'

            msg = 'Uid:'+  uid + ' Pass:'+ npass
            print(msg)
            #send_sms(msg, data[0][2])
        
    return(resp)

def save_pass_out(uid,newp,oldp):
    cursor = connections['aptrexam_db'].cursor()
    query = "select user_paswd, role_id,mobile_num from  aptrexam.puser_master where status = '1' and user_id = %s "
    
    vars = uid,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    msg = 'No data'
    
    if len(data) > 0:
        if oldp != data[0][0]:
            msg = 'old/SMS Password incorrect'
        if oldp == newp:
            msg = ' not complient with Password polacy'
        if validate_p(newp):
            query = "UPDATE aptrexam.puser_master SET  user_paswd=%s,  pass_type='1' WHERE user_id = %s"
            vars = (newp,uid)
            cursor.execute(query, vars)
            msg = 'Password Updated Successfully'
        else:
            msg = ' not complient with Password polacy'
    return(msg)

def setpass(uid,dt): 
    resp = {}
    resp['typ'] = '0'
    if dt['newpass'] != dt['retpass']:
        resp['msg'] = 'retype Password not matching New Password'
        return(resp)
    print(dt)
    if uid[:2] == '10':
        gmsg = save_pass(uid[2:],dt['newpass'],dt['oldpass'])
        
        resp['msg'] = gmsg['message']
        print(resp)
    else:
        gmsg = save_pass_out(uid,dt['newpass'],dt['oldpass'])
        resp['msg'] = gmsg
        if gmsg[:1] == 'P':
            resp['typ'] = '1'
    return(resp)

def validate_p(value):
    is_cap = 0
    is_num = 0
    is_sp = 0
    is_small = 0

    if(len(value) < 10):
       return('Length must be > 8 ')
    for ch in value:
        if ch.isdigit():
            is_num = 1
        if ch.isupper():
            is_cap = 1
        if ch.islower():
            is_small = 1
        if is_spc(ch):
            is_sp = 1
    if(is_num == 0):
        return('No Number in Password')
    if(is_cap == 0):
        return('No Capitals in Password')
    if(is_small == 0):
        return('No small in Password')
    if(is_sp == 0):
        return('No special Charecter in Password')
    return(True)
        

def is_spc(ch):
    spchar = '#$%^*!()!@<>{}[]/&%~="'
    y = False
    if(spchar.find(ch) > 0):
        y = True
    return(y)

def get_logsts(uid,nkey):
    cursor = connections['aptrexam_db'].cursor()
    
    
    query = " SELECT object_id, sessn_id,  ulogin, ulogout FROM aptrexam.puser_sessn where user_id =%s and ulogout is null order by ulogin desc"

    vars = uid,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    dt = {}

    dt['sts'] = 'new'
    cdtm = datetime.datetime.now()

    query = " SELECT  ulogin FROM aptrexam.puser_sessn where user_id =%s  order by ulogin desc LIMIT 1"
    
    cursor.execute(query, vars)
    data1 = cursor.fetchall() 
    llgn = cdtm
    if len(data1) > 0:
        llgn = data1[0][0]
    query = "INSERT INTO aptrexam.puser_sessn (sessn_id, user_id, ulogin) VALUES(%s, %s, %s);"
    vars = (nkey,uid,cdtm)
    cursor.execute(query, vars)
    if len(data) > 0:
        dt['sts'] = 'old'
        slst = []
        
        for dtt in data:
            slst.append(dtt[1])
            
            query = "UPDATE aptrexam.puser_sessn SET ulogout=%s where object_id = %s;"
            vars = (cdtm,dtt[0])
            cursor.execute(query, vars)
        
        dt['slst'] = slst
    
         
        
        
    dt['llgn'] = llgn
    return(dt)