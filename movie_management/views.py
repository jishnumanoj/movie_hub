from django.shortcuts import render

from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework import authentication,permissions

from movie_management.serializers import MovieSerializer

from movie_management.models import Movie

# Create your views here.

class MovieListCreateView(CreateAPIView,ListAPIView):
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAdminUser]
    
    serializer_class = MovieSerializer
    
    queryset = Movie.objects.all()   
    
class MovieRetrieveUpdateDestroyView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAdminUser]
    
    serializer_class = MovieSerializer
    
    queryset = Movie.objects.all()
    