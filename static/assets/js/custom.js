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
    $('.qty-btn').click(function(e) {
        e.preventDefault();

        var productId = $(this).closest('.qty-input').find('.product_id').val();
        var quantity = parseInt($(this).closest('.qty-input').find('.prod_qty').val());

        // Increment or decrement the quantity based on the button clicked
        if ($(this).hasClass('btn-up')) {
            quantity += 1;
        } else {
            quantity -= 1;
        }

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
                // Extract the updated subtotal from the response
                var subtotal = response.subtotal;
    
                // Update the subtotal element in the HTML
                var subtotalId = '#prod_subtotal_' + productId; // Construct the id dynamically
                $(subtotalId).text('$ ' + subtotal);
    
            },
            error: function(xhr, status, error) {
                alert('Error updating quantity: ' + error);
            }
        });
    });
});
