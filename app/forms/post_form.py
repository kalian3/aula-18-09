from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, SubmitField
from wtforms.validators import DataRequired

class PostForm(FlaskForm):
    body = StringField('Nome de Usuário', validators=[DataRequired(message="Por favor, preencha o nome de usuário.")])
    
    submit = SubmitField('Salvar')