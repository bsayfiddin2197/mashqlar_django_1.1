from django.contrib import admin
from django.urls import path
from apps.views import home, room, soon, sponge, dijongo


urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', home),
    path('room/', room),
    path('soon/', soon),
    path('sponge/', sponge),
    path('dijongo/', dijongo),

]
