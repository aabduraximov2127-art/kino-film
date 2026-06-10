from django import forms
from .models import Post,CustomUser,Director,UserProfile
from . import models


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'rasm']
        
        
class RegisterForm(forms.ModelForm):
    password1=forms.CharField(widget=forms.PasswordInput)
    password2=forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model=CustomUser
        fields=['email', 'full_name', 'avatar', 'bio']
        
    def clean(self):
        cleaned_data=super().clean()
        if cleaned_data.get('password1') != cleaned_data.get('password2'):
            raise forms.ValidationError("Parol Bir xil Emas!")
        return cleaned_data
    
    def save(self,commit=True):
        user=super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        
        if commit:
            user.save()
        return user
    
class LoginForm(forms.Form):
    email=forms.EmailField()
    password=forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model=CustomUser
        fields=['email', 'password']
        
class UpdateProfileForm(forms.ModelForm):
    
    class Meta:
        model=UserProfile
        fields=['bio','website','location']
        
class DirectorForm(forms.ModelForm):
    class Meta:
        model=Director
        fields=['country','birth_year','photo','awards']
        

class UserForm(forms.ModelForm):
    class Meta:
        model=models.CustomUser
        fields=['email','full_name','avatar','bio']
        