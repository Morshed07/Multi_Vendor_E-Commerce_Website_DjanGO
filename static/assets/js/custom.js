$(document).ready(function() {
    // Increment quantity
    $(document).on('click', '.btn-up', function(e) {
        e.preventDefault();
        var inputField = $(this).closest('.qty-input').find('.prod_qty');
        var currentValue = parseInt(inputField.val());
        var maxValue = parseInt(inputField.data('max_value'));

        if (!isNaN(currentValue) && currentValue < maxValue) {
            inputField.val(currentValue + 1);
        }
    });

    // Decrement quantity
    $(document).on('click', '.btn-down', function(e) {
        e.preventDefault();
        var inputField = $(this).closest('.qty-input').find('.prod_qty');
        var currentValue = parseInt(inputField.val());
        var minValue = parseInt(inputField.data('min_value'));

        if (!isNaN(currentValue) && currentValue > minValue) {
            inputField.val(currentValue - 1);
        }
    });
});

 // AJAX function to add product to cart
 $(document).on('click', '.add-to-cart-btn', function(e) {
    e.preventDefault();
    var productId = $(this).data('product-id');
    $.ajax({
        url: '/add-to-cart/' + productId + '/',
        type: 'POST',
        dataType: 'json',
        success: function(response) {
            var message = response.message; // Extract the message from the JSON response
    
            // Check if message is defined before using it
            if (message) {
                // Display the message in an Alertify alert
                alertify.success( message);
            } else {
                alertify.alert('Error', 'Message not found in JSON response');
            }
            $('#cart-container').load(location.href + ' #cart-container');
        },
        error: function(xhr, status, error) {
            alert('Error: ' + error);
        }
    });
});

$(document).ready(function() {
    $(document).on('click', '.qty-btn', function(e) {
        e.preventDefault();
        e.stopPropagation();

        var productId = $(this).closest('.qty-input').find('.product_id').val();
        var quantity = parseInt($(this).closest('.qty-input').find('.prod_qty').val());

        

        // Ensure quantity is within bounds
        quantity = Math.max(quantity, 1); // Minimum quantity of 1
        var maxValue = parseInt($(this).closest('.qty-input').find('.prod_qty').data('max_value'));
        quantity = Math.min(quantity, maxValue); // Maximum quantity

        var token = $('input[name=csrfmiddlewaretoken]').val();

        $.ajax({
            type: 'POST',
            url: '/update-cart-item/',
            data: {
                'product_id': productId,
                'quantity': quantity,
                'csrfmiddlewaretoken': token
            },
            success: function(response) {
                // Update the cart item display and recalcul
                $('.cart-data').load(location.href + ' .cart-data');
            },
            error: function(xhr, status, error) {
                alert('Error updating quantity: ' + error);
            }
        });
    });
});


// AJAX function to delete product to cart
$(document).ready(function() {
    $(document).on('click', '.remove', function(e) {
        e.preventDefault();
        var productId = $(this).data('product-id'); // Fetch the product ID
        var quantity = -parseInt($(this).closest('.action').find('.prod_qty').val());
        console.log(quantity);
        var csrfToken = $('input[name="csrfmiddlewaretoken"]').val();  // Fetch CSRF token from the page
        
        $.ajax({
            url: '/update-cart-item/',
            type: 'POST',
            data: {
                'product_id': productId,
                'quantity': quantity,
                'csrfmiddlewaretoken': csrfToken
            },
            success: function(response) {
                var message = response.message; // Extract the message from the JSON response
        
                // Check if message is defined before using it
                if (message) {
                    // Display the message in an Alertify alert
                    alertify.warning(message);
                } else {
                    alertify.alert('Error', 'Message not found in JSON response');
                }
                $('#cart-container').load(location.href + ' #cart-container');
                $('.shop-cart').load(location.href + ' .shop-cart');
                
                
            },
            error: function(xhr, status, error) {
                alert('Error: ' + error);
            }
        });
    });
});



//clear whole cart
$(document).ready(function() {
    $(document).on('click', '#clear-cart', function() {
        $.ajax({
            type: 'POST',
            url: '/delete-cart/',
            data: {
                clear_cart: 'True'
            },
            success: function(response) {
                var message = response.message; // Extract the message from the JSON response

                // Check if message is defined before using it
                if (message) {
                    // Display the message in an Alertify alert
                    alertify.success(message);
                } else {
                    alertify.alert('Error', 'Message not found in JSON response');
                }
                $('.shop-cart').load(location.href + ' .shop-cart');
                $('#cart-container').load(location.href + ' #cart-container');

            },
            error: function(xhr, status, error) {
                alert('Error: ' + error);
            }
        });
    });
});

$(document).ready(function() {
    // Hide the total line initially
    $('.total-line').hide();

    // Toggle the visibility of the total line when the link is clicked
    $('.link-forward').click(function() {
        $('.total-line').toggle();
    });
});
