from rest_framework import serializers
from .models import Examination, GradingSystem, StudentResult


class ExaminationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Examination
        fields = '__all__'


class GradingSystemSerializer(serializers.ModelSerializer):
    class Meta:
        model = GradingSystem
        fields = '__all__'

    def validate(self, attrs):
        instance = self.instance or GradingSystem(**attrs)

        if self.instance:
            for key, value in attrs.items():
                setattr(instance, key, value)

        instance.full_clean()
        return attrs


class StudentResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentResult
        fields = '__all__'