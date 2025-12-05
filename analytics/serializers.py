from rest_framework import serializers

class AnalyticsOutputSerializer(serializers.Serializer):
    """
    Serializer to enforce the custom x, y, z output structure for all APIs.
    """
    x = serializers.CharField(help_text="The primary grouping/period label.")
    y = serializers.IntegerField(help_text="The secondary metric (e.g., number of blogs, views in performance).")
    z = serializers.CharField(help_text="The tertiary metric (e.g., total views, growth percentage).")
    
    class Meta:
        fields = ['x', 'y', 'z']