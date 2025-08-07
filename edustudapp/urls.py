from django.urls import path
from .views import *

urlpatterns = [   
   # path('api/<int:roll>/', edutrackview.as_view(), name='insertview'),
   # path('query/', edutrackview2.as_view(), name='insertview2'),
   path('insert/', edutrackview3.as_view(), name='insertview3'),
   # path('api/<int:roll>/', edutrackview, name='insertview'),
   # path('query/', edutrackview2, name='insertview2'),
   # path('body/', edutrackview3, name='insertview3'),
   path('getall/', getallview.as_view(), name='getview3'),
   path('getone/',getone.as_view(),name="getone"),
   path("byname/", getbyname.as_view(), name="getbyname"),
   path('byaddress/', getbyaddress.as_view(), name="getbyaddress"),
   path("namestartwith/", namestartwith.as_view(), name="namestartwith"),
   path('topper/', topper.as_view(), name="topper"),
   path('count/', countview.as_view(), name="countview"),
   path('greater/', greaterthanview.as_view(), name="greaterthanview"),
   path('less/', lessthanview.as_view(), name="lessthanview"),
   path('delete/',deleteview.as_view(),name='delete-stud'),
   path('update/', edutrackview3.as_view(), name='update-stud'),
]
