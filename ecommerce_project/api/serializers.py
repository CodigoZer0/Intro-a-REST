from django.utils.text import slugify
from rest_framework import serializers
from product.models import Product


class ProductSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField(read_only=True)
    edit_url = serializers.SerializerMethodField(read_only=True)
    delete_url = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id",
            "user",
            "title",
            "slug",
            "description",
            "price",
            "image",
            "featured",
            "active",
            "timestamp",
            "is_digital",
            "url",
            "edit_url",
            "delete_url",
        ]
        read_only_fields = ["id", "timestamp", "url", "edit_url", "delete_url"]

    def get_url(self, obj):
        return obj.get_absolute_url()

    def get_edit_url(self, obj):
        return obj.get_edit_url()

    def get_delete_url(self, obj):
        return obj.get_delete_url()

    def validate_slug(self, value):
        qs = Product.objects.filter(slug=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("Ya existe un producto con este slug.")
        return value

    def create(self, validated_data):
        if not validated_data.get("slug") and validated_data.get("title"):
            base_slug = slugify(validated_data["title"])
            slug = base_slug
            counter = 1
            while Product.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            validated_data["slug"] = slug
        return super().create(validated_data)