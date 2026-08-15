from django import forms

#Inherit Form Class ==>forms.Form
class StdForm(forms.Form):  #StdForm is a child class of Form class
    #name, rollno, marks
    name = forms.CharField()
    rollno = forms.IntegerField()
    marks = forms.FloatField()


