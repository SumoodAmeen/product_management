from rest_framework import serializers
from .models import User
from .models import Product, orderItems, Orders

class userSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'role']

    def create(self, validated_data):
        role = validated_data.get('role', 'customer')
        if role == 'admin':
            validated_data['is_staff'] = True
            validated_data['is_superuser'] = True
        else:
            validated_data['is_staff'] = False
            validated_data['is_superuser'] = False

        user = User.objects.create_user(**validated_data)
        return user

class productSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'title', 'productPrice', 'productQuantity']

class orderItemSerializer(serializers.ModelSerializer):
    product = productSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all(), source='product', write_only=True)
    price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = orderItems
        fields = ['id', 'product', 'product_id', 'orderQuantity', 'price']


class orderSerializer(serializers.ModelSerializer):
    items = orderItemSerializer(many=True)
    customer = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Orders
        fields = ['id', 'customer', 'placedAt', 'totalPrice', 'items']

    def create(self, validated_data):
        itemsData = validated_data.pop('items')
        order = Orders.objects.create(**validated_data)
        total = 0

        for item in itemsData:
            product = item['product']
            quantity = item['orderQuantity']

            if product.productQuantity < quantity:
                raise serializers.ValidationError(
                    {"error": f"Not enough stock for {product.title}. Available: {product.productQuantity}"}
                )

            product.productQuantity -= quantity
            product.save()

            price = product.productPrice * quantity
            orderItems.objects.create(order=order, product=product, orderQuantity=quantity, price=price)
            total += price

        order.totalPrice = total
        order.save()
        return order




