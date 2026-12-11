from rest_framework import serializers

from .models import Author, Genre, Record


class AuthorSerializer(serializers.ModelSerializer):
    created_by = serializers.CharField(source='created_by.username', read_only=True)

    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Author
        fields = ('id', 'name', 'created_by', 'featured')
        read_only_fields = ('featured',)

    def validate_name(self, value):
        if value.casefold() == 'admin':
            raise serializers.ValidationError('Choose a name other than admin.')
        return value


class AuthorListSerializer(AuthorSerializer):
    class Meta(AuthorSerializer.Meta):
        fields = ('id', 'name')


class GenreSerializer(serializers.ModelSerializer):
    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Genre
        fields = ('id', 'name')


class RecordSerializer(serializers.ModelSerializer):
    class Meta:  # pyright: ignore[reportIncompatibleVariableOverride]
        model = Record
        fields = ('id', 'title', 'created_at', 'updated_at', 'is_deleted', 'deleted_at')
        read_only_fields = ('is_deleted', 'deleted_at')
