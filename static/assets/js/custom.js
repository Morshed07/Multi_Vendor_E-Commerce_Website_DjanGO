////showtoast
// Define the showToast function globally
function showToast(type, message) {
    let icon;
    if (type === 'success') {
        icon = 'fa-solid fa-circle-check';
    } else if (type === 'error') {
        icon = 'fa-solid fa-circle-exclamation';
    } else if (type === 'warning') {
        icon = 'fa-solid fa-triangle-exclamation';
    } else if (type === 'info') {
        icon = 'fa-solid fa-circle-info';
    }

    let notifications = document.querySelector('.notifications');
    let newToast = document.createElement('div');
    newToast.innerHTML = `
        <div class="toast ${type}">
            <i class="${icon}"></i>
            <div class="content">
                <div class="title">${type.charAt(0).toUpperCase() + type.slice(1)}</div>
                <span>${message}</span>
            </div>
            <i class="fa-solid fa-xmark" onclick="(this.parentElement).remove()"></i>
        </div>`;
    notifications.appendChild(newToast);
    newToast.timeOut = setTimeout(
        () => newToast.remove(), 5000
    );
}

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
            showToast(response.type, response.message);
            if (response.type === 'success') {
                $('#cart-container').load(location.href + ' #cart-container');
            }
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
                showToast('error', 'Cart item updated successfully');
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

// place-order functionality
$(document).ready(function() {
    $('#submit-order-btn').click(function(event) {
        // Prevent default form submission
        event.preventDefault();

        // Get values from all fields
        var f_name = $('#f_name').val();
        var l_name = $('#l_name').val();
        var email = $('#email').val();
        var number = $('#number').val();
        var address = $('#address').val();
        var city = $('#city').val();
        var state = $('#state').val();
        var country = $('#country').val();
        var zipCode = $('#zip_code').val();
        // Get the selected payment method value
        var paymentMethod = $('#payment-method').val();
        // Get the grand total value
        var grandTotal = Math.round(parseFloat($('#finalAmount').val()));
        var csrfToken = $('input[name="csrfmiddlewaretoken"]').val();  // Fetch CSRF token from the page

        if (!f_name || !l_name || !email || !number || !address || !city || !state || !country || !zipCode) {
            alertify.error('Please fill in all required fields.'); // Display an error message
        } else {
            // Proceed with the AJAX request
            $.ajax({
                url: '/place-order/',  // Replace with your view URL
                method: 'POST',
                data: {
                    'grand_total': grandTotal,
                    'csrfmiddlewaretoken': csrfToken,
                    'payment_method': paymentMethod,
                    'f_name': f_name,
                    'l_name': l_name,
                    'email': email,
                    'mobile_number': number,
                    'address': address,
                    'city': city,
                    'state': state,
                    'country': country,
                    'zip_code': zipCode
                },
                success: function(response) {
                    var message = response.message; // Extract the message from the JSON response

                    // Check if message is defined before using it
                    if (response.redirect_url) {
                        // Display the message
                         // Redirect to the URL
                        alertify.success(response.message);
                        window.location.href = response.redirect_url;
                    } else {
                        alertify.alert('Error', 'Message not found in JSON response');
                    }
                }
            });
        }
        
            
        
    });
});

// filter products

$(document).ready(function(){
    $(".filter-checkbox, #price_filter_btn").on('click', function(){
        let filter_object = {};
        $(".filter-checkbox").each(function(){
            let filter_value = $(this).val();
            let filter_key = $(this).data("filter");
            var minPrice = $("#price_min").val();
            var maxPrice = $("#price_max").val();
            filter_object.minPrice = minPrice;
            filter_object.maxPrice = maxPrice;  
            // Use jQuery to select checked checkboxes
            filter_object[filter_key] = Array.from(document.querySelectorAll('input[data-filter="' + filter_key + '"]:checked')).map(function(el) {
                return el.value;
            });
        });
        console.log(filter_object);
        $.ajax({
            url: '/filter-products/',
            type: 'GET',
            data: filter_object,
            dataType: 'json',
            success: function(response) {
                // Handle successful response
                if (response && response.data) {
                    // Update the product list container with the filtered product list HTML
                    $('#product-list-container').html(response.data);
                } else {
                    // Handle empty or invalid response
                    console.error('Empty or invalid response from server');
                }
            }
        });
    });
});

// price range slider

const rangevalue =  
    document.querySelector(".slider-container .price-slider"); 
const rangeInputvalue =  
    document.querySelectorAll(".range-input input"); 
  
// Set the price gap 
let priceGap = 100; 
  
// Adding event listners to price input elements 
const priceInputvalue =  
    document.querySelectorAll(".price-input input"); 
for (let i = 0; i < priceInputvalue.length; i++) { 
    priceInputvalue[i].addEventListener("input", e => { 
  
        // Parse min and max values of the range input 
        let minp = parseInt(priceInputvalue[0].value); 
        let maxp = parseInt(priceInputvalue[1].value); 
        let diff = maxp - minp 
  
        if (minp < 0) { 
            alert("minimum price cannot be less than 0"); 
            priceInputvalue[0].value = 0; 
            minp = 0; 
        } 
  
        // Validate the input values 
        if (maxp > 10000) { 
            alert("maximum price cannot be greater than 10000"); 
            priceInputvalue[1].value = 10000; 
            maxp = 10000; 
        } 
  
        if (minp > maxp - priceGap) { 
            priceInputvalue[0].value = maxp - priceGap; 
            minp = maxp - priceGap; 
  
            if (minp < 0) { 
                priceInputvalue[0].value = 0; 
                minp = 0; 
            } 
        } 
  
        // Check if the price gap is met  
        // and max price is within the range 
        if (diff >= priceGap && maxp <= rangeInputvalue[1].max) { 
            if (e.target.className === "min-input") { 
                rangeInputvalue[0].value = minp; 
                let value1 = rangeInputvalue[0].max; 
                rangevalue.style.left = `${(minp / value1) * 100}%`; 
            } 
            else { 
                rangeInputvalue[1].value = maxp; 
                let value2 = rangeInputvalue[1].max; 
                rangevalue.style.right =  
                    `${100 - (maxp / value2) * 100}%`; 
            } 
        } 
    }); 
  
    // Add event listeners to range input elements 
    for (let i = 0; i < rangeInputvalue.length; i++) { 
        rangeInputvalue[i].addEventListener("input", e => { 
            let minVal =  
                parseInt(rangeInputvalue[0].value); 
            let maxVal =  
                parseInt(rangeInputvalue[1].value); 
  
            let diff = maxVal - minVal 
              
            // Check if the price gap is exceeded 
            if (diff < priceGap) { 
              
                // Check if the input is the min range input 
                if (e.target.className === "min-range") { 
                    rangeInputvalue[0].value = maxVal - priceGap; 
                } 
                else { 
                    rangeInputvalue[1].value = minVal + priceGap; 
                } 
            } 
            else { 
              
                // Update price inputs and range progress 
                priceInputvalue[0].value = minVal; 
                priceInputvalue[1].value = maxVal; 
                rangevalue.style.left = 
                    `${(minVal / rangeInputvalue[0].max) * 100}%`; 
                rangevalue.style.right = 
                    `${100 - (maxVal / rangeInputvalue[1].max) * 100}%`; 
            } 
        }); 
    } 
}

// load more products

$(document).ready(function(){
    $("#loadmore").on('click', function(){
        var currentProducts = $(".product-box").length;
        // var nextProducts = currentProducts + 4;
        var limit = $(this).attr('data-limit');
        var total = $(this).attr('data-total');
        $.ajax({
            url: '/load-more-products/',
            data: {
                limit : limit,
                offset : currentProducts,
            },
            dataType: 'json',
            beforeSend: function(){
                $("#loadmore").attr('disabled',true);
                $(".load-more-icon").addClass("fa-spin");
            },
            success: function(response) {
                $("#product-list-container").append(response.data);
                $("#loadmore").attr('disabled', false);
                $(".load-more-icon").removeClass('fa-spin', true);
            
                var totalShowing = $(".product-box").length;
                if (totalShowing == total) {
                    $("#loadmore").hide();
                }
            }
        });
    });
});