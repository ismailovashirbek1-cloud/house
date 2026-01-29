from .models import UserProfile, Property, Review
from modeltranslation.translator import TranslationOptions,register

@register(UserProfile)
class UserProfileTranslationOptions(TranslationOptions):
    fields = ('role', 'preferred_language')


@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('tittle', 'description', 'property_type', 'region', 'city',
              'district', 'address', 'area', 'condition')


@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)
    