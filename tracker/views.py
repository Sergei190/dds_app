from rest_framework import viewsets, filters
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Status, Type, Category, SubCategory, DDSRecord
from .serializers import *
from django.db import transaction


class StatusViewSet(viewsets.ModelViewSet):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer

class TypeViewSet(viewsets.ModelViewSet):
    queryset = Type.objects.all()
    serializer_class = TypeSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class SubCategoryViewSet(viewsets.ModelViewSet):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategorySerializer

class DDSRecordViewSet(viewsets.ModelViewSet):
    queryset = DDSRecord.objects.all()
    serializer_class = DDSRecordSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['status__name', 'type__name', 'category__name', 'subcategory__name']
    ordering_fields = ['custom_date', 'amount']

class HomeView(ListView):
    model = DDSRecord
    template_name = "home.html"
    context_object_name = 'ddsrecords'

class DDSRecordCreateView(CreateView):
    model = DDSRecord
    fields = '__all__'
    template_name = 'add_ddsrecord.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        self.object = form.save()
        return super().form_valid(form)


class DDSRecordUpdateView(UpdateView):
    model = DDSRecord
    fields = '__all__'
    template_name = 'update_ddsrecord.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        self.object = form.save()
        return super().form_valid(form)


class DDSRecordDeleteView(DeleteView):
    model = DDSRecord
    template_name = 'delete_ddsrecord.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        self.object = form.save()
        return super().form_valid(form)
