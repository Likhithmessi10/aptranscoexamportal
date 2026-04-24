from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.utils.translation import gettext_lazy as _
import os
from datetime import datetime, timedelta
from django.db import connections

def validate_alnum(value):
    ch_avoid = '()!@<>{}[]/&%~="'
    is_val = 1
    for ch in value:
        if(ch_avoid.find(ch) > 0):
            is_val = 0
    if is_val == 0:
        raise ValidationError(
            _('%(value)s is not valid name'),
            params={'value': value},
        )


def validate_idalnum(value):
    ch_avoid = '<>{}[]/&%~="'
    is_val = 1
    for ch in value:
        if(ch_avoid.find(ch) > 0):
            is_val = 0
    if len(value) > 7:
        is_val = 2
    if is_val == 0:
        raise ValidationError(
            _('%(value)s is not valid name'),
            params={'value': value},
        )
    if is_val == 2:
        raise ValidationError(
            _('%(value)s must be less than 8'),
            params={'value': value},
        )


def validate_num(value):

    if value.isnumeric() == False:
        raise ValidationError(
            _('%(value)s is not valid ID'),
            params={'value': value},
        )

def mob_exists(num):
    cursor = connections['aptrexam_db'].cursor()
    query = "select user_id  from  aptrexam.puser_master where  mobile_num = %s "
    
    vars = num,
    cursor.execute(query, vars)
    data = cursor.fetchall()
    
    
    if len(data) > 0:
        return(True)
    return(False)

def validate_mob(value):
    fnum = '6789'
    if (value.isnumeric() == False) or (len(value) != 10) or ( fnum.find(value[:1]) == -1) :
        raise ValidationError(
            _('%(value)s is not valid mobile'),
            params={'value': value},
        )
    if mob_exists(value):
       raise ValidationError(
            _('%(value)s mobile number used for another user'),
            params={'value': value},
        ) 



def validate_id(value):
    if (value.isnumeric() == False) or (len(value) > 7):
        raise ValidationError(
            _('%(value)s is not valid mobile'),
            params={'value': value},
        )


def validate_file_ext(value):

    ext = os.path.splitext(value.name)[1]  # [0] returns path+filename
    valid_extensions = ['.pdf']
    if not ext.lower() in valid_extensions:
        raise ValidationError('Unsupported file extension.')


def is_spc(ch):
    spchar = '$%^*!()!@<>{[}]/&%~="#'
    y = False
    if(spchar.find(ch) > -1):
        y = True
    
    return(y)


def validate_pass(value):
    is_cap = 0
    is_num = 0
    is_sp = 0
    is_small = 0

    if(len(value) < 10):
        raise ValidationError(
            _('%(value)s must atleast 10 charecters'),
            params={'value': value},)
    else:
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
            raise ValidationError(
                _('%(value)s must contain number'),
                params={'value': value},)
        if(is_cap == 0):
            raise ValidationError(
                _('%(value)s must contain Capital letter'),
                params={'value': value},)
        if(is_small == 0):
            raise ValidationError(
                _('%(value)s must contain Small letter'),
                params={'value': value},)
        if(is_sp == 0):
            raise ValidationError(
                _('%(value)s must contain symbols Ex: @,$...'),
                params={'value': value},)
        
def validate_newdate(value):
    sdt = value.strftime("%Y-%m-%d")
    edt = datetime.strptime(sdt,"%Y-%m-%d")
    tdate = datetime.now()#-timedelta(days=1)
       
    if edt < tdate:
        
        raise ValidationError(
            _('Date not Valid'),
            params={'value': value},
        )