from django.shortcuts import render
from .models import Portfolio

# Create your views here.
from django.http import HttpResponse

def index(request):
    # Retrieve active portfolios
    active_portfolios = Portfolio.objects.filter(
        is_active=True
    )

    return render(
        # HTTP request
        request,
        #Template Django is rendering
        'portfolio_app/index.html',
        #Context dictionary
        {'active_portfolios': active_portfolios}
    )

from django.views.generic import ListView
from .models import Student

# List = all
# path must be created and put in urls.py
class StudentListView(ListView):
    model = Student
    template_name = 'portfolio_app/student_list.html'
    context_object_name = 'students'

# must import for every View
# not every class
from django.views.generic import DetailView
from .models import Student

    # Detail = specific
class StudentDetailView(DetailView):
    model = Student
    template_name = 'portfolio_app/student_detail.html'
    context_object_name = 'student'

class PortfolioDetailView(DetailView):
    model = Portfolio
    template_name = 'portfolio_app/portfolio_detail.html'
    context_object_name = 'portfolio'

from django.urls import reverse
from django.views.generic.edit import CreateView

class PortfolioCreateView(CreateView):
    model = Portfolio
    fields = ['student', 'title', 'about', 'contact_email', 'is_active']
    template_name = 'portfolio_app/portfolio_form.html'

    def get_success_url(self):
        return reverse('portfolio-detail', kwargs={'pk': self.object.pk})

class StudentCreateView(CreateView):
    model = Student
    fields = ['name', 'email', 'major']
    template_name = 'portfolio_app/student_form.html'

    def get_success_url(self):
        return reverse(
            'student-detail',
            kwargs={'pk': self.object.pk}
        )