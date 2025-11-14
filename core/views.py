from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from .models import Movie
from .serializers import MovieSerializer
from rest_framework.filters import SearchFilter
# Create your views here.



class MovieModelMOvieSet(ModelViewSet):
    serializer_class = MovieSerializer
    queryset = Movie.objects.all()
    filter_backends = [SearchFilter]
    search_fields = ["nomi"]

    def get_queryset(self):
        movies = super().get_queryset()
        janri = self.request.query_params.get("janr")
        nomi = self.request.query_params.get("nomi")
        yil = self.request.query_params.get("yil")
        rejissor = self.request.query_params.get("rejissor")

        if janri:
            movies = movies.filter(janr__icontains = janri)

        if nomi:
            movies = movies.filter(nomi__icontains = nomi)

        if yil:
            movies = movies.filter(yil__icontains = yil)
        
        if rejissor:
            movies = movies.filter(sejissor__icontains = rejissor)
        
        return movies
    
