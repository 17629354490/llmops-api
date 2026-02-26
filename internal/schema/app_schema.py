from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired, Length

class CompletionReq(FlaskForm):
    
    """"基础聊天接口参数校验"""
    query = StringField('query', validators=[
        DataRequired(message='用户的提问是必填的'),
        Length(max=1000, message='用户的提问长度不能超过1000个字符')
    ])
  