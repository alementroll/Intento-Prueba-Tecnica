from rest_framework import viewsets, filters, status
from django.db.models import ProtectedError
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from .models import Categoria, Producto
from .serializers import CategoriaSerializer, ProductoSerializer


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response({"detalle": "No se puede borrar una categoría que tenga productos enlazados"}, status=status.HTTP_409_CONFLICT)


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["nombre"]

    def get_queryset(self):
        queryset = Producto.objects.all()
        categoria = self.request.query_params.get("categoria")
        if categoria:
            if not categoria.isdigit():
                raise ValidationError({"categoria":"Solo se permiten dígitos"})
            queryset = queryset.filter(categoria = categoria)
        return queryset
        