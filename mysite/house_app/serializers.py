from rest_framework import serializers
from .models import UserProfile, Property, Review
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('first_name', 'username', 'password', 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user



class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        return UserProfile.objects.create_user(**validated_data)


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'role', 'preferred_language']


class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = ['images']


class PropertyDetailSerializer(serializers.ModelSerializer):
    seller = UserProfileSerializer(read_only=True)

    class Meta:
        model = Property
        fields = [
            'id', 'tittle', 'description', 'property_type', 'region', 'city', 'district',
            'address', 'area', 'price', 'rooms', 'floor', 'total_floors', 'condition',
            'images', 'documents', 'seller'
        ]


class PropertyListSerializer(serializers.ModelSerializer):
    seller = UserProfileSerializer(read_only=True)
    avg_rating = serializers.SerializerMethodField()
    reviews = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = ['id', 'tittle', 'price', 'seller', 'avg_rating', 'reviews']

    def get_avg_rating(self, obj):
        reviews = obj.review_set.all()
        if not reviews.exists():
            return 0
        return sum(r.rating for r in reviews) / reviews.count()

    def get_reviews(self, obj):
        return ReviewSerializer(obj.review_set.all(), many=True).data

class ReviewSerializer(serializers.ModelSerializer):
    author = UserProfileSerializer(read_only=True)
    seller = UserProfileSerializer(read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'author', 'seller', 'rating', 'comment', 'created_at']
