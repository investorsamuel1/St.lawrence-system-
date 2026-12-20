from rest_framework import serializers
from .models import (
    AcademicYear,
    ClassLevel,
    Stream,
    Subject,
    TeachingAssignment
)


class AcademicYearSerializer(serializers.ModelSerializer):
    class Meta:
        model = AcademicYear
        fields = '__all__'

    def validate(self, attrs):
        instance = self.instance or AcademicYear(**attrs)

        if self.instance:
            for key, value in attrs.items():
                setattr(instance, key, value)

        instance.full_clean()
        return attrs


class ClassLevelSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClassLevel
        fields = '__all__'

    def validate(self, attrs):
        instance = self.instance or ClassLevel(**attrs)

        if self.instance:
            for key, value in attrs.items():
                setattr(instance, key, value)

        instance.full_clean()
        return attrs


class StreamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Stream
        fields = '__all__'

    def validate(self, attrs):
        instance = self.instance or Stream(**attrs)

        if self.instance:
            for key, value in attrs.items():
                setattr(instance, key, value)

        instance.full_clean()
        return attrs


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'


class TeachingAssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeachingAssignment
        fields = '__all__'

    def validate(self, attrs):
        instance = self.instance or TeachingAssignment(**attrs)

        if self.instance:
            for key, value in attrs.items():
                setattr(instance, key, value)

        instance.full_clean()
        return attrs