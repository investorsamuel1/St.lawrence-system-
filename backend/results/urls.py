from rest_framework.routers import DefaultRouter
from .views import (
    ExaminationViewSet,
    GradingSystemViewSet,
    StudentResultViewSet
)

router = DefaultRouter()

router.register('examinations', ExaminationViewSet)
router.register('grading', GradingSystemViewSet)
router.register('student-results', StudentResultViewSet)

urlpatterns = router.urls