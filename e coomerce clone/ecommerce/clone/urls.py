from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path("",views.home,name="home"),
    path("details/",views.details,name="details"),
    path("form/",views.forms,name="forms"),
    path("ticks/",views.tick,name="tick"),
    path("ticks/",views.tick,name="tick"),
    path("signin/",views.signin,name="signin"),
    path("signup/",views.signup,name="signup"),
    path("acc/",views.account,name="account"),

]
