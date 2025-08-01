from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import ContactViewSet, BookingViewSet, FeedbackViewSet  , FoodViewSet

router = DefaultRouter()
router.register(r'contact', ContactViewSet , basename= 'ContactViewSet')
router.register(r'booking', BookingViewSet , basename= 'BookingViewSet' )
router.register(r'feedback',  FeedbackViewSet , basename= 'FeedbackViewSet')
router.register(r'food', FoodViewSet , basename= 'FoodViewSet')

urlpatterns = [
    path('', include(router.urls))
]