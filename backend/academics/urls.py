from rest_framework.routers import DefaultRouter
from .views import (
    AcademicYearViewSet,
    ClassLevelViewSet,
    StreamViewSet,
    SubjectViewSet,
    TeachingAssignmentViewSet
)

router = DefaultRouter()

router.register(r'academic-years', AcademicYearViewSet)
router.register(r'classes', ClassLevelViewSet)
router.register(r'streams', StreamViewSet)
router.register(r'subjects', SubjectViewSet)
router.register(r'teaching-assignments', TeachingAssignmentViewSet)

urlpatterns = router.urls