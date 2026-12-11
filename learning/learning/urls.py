from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('base.urls')),
    path('base/', include('base.record_urls')),
    path('generic/', include('generic.urls')),
    path('api/', include('authentication.urls')),
    path('api/', include('organization.urls')),
    path('api/', include('student_management.urls')),
    path('auth/', include(('authentication.urls', 'authentication'), namespace='auth')),
    path('authentication/', include(('authentication.urls', 'authentication'), namespace='authentication')),
    path('user/', include(('authentication.urls', 'authentication'), namespace='user')),
    path('organization/', include('organization.lesson_urls')),
    path('teacher/', include('teaching.urls')),
    path('parent/', include('parent.urls')),
    path('student/', include('student_management.lesson_urls')),
]
