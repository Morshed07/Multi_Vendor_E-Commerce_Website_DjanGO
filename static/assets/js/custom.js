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



// increment/decrement quantity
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
$(document).ready(function() {
    var selectedColor = 'no color';
    var selectedSize = 'no size'; // You can similarly handle size selection

    // Handle color selection
    $('.c-link').on('click', function(event) {
        event.preventDefault();
        selectedColor = $(this).data('color-title');
       
        $(this).toggleClass("selected");
    });
    $('.s-link').on('click', function(event) {
        event.preventDefault();
        selectedSize = $(this).data('size');
       
        $(this).toggleClass("selected");
    });

    // Handle adding to cart
    $(document).on('click', '.add-to-cart-btn', function(e) {
        e.preventDefault();
        var productId = $(this).data('product-id'); // Assuming you have a data attribute with product ID

        $.ajax({
            url: '/add-to-cart/' + productId + '/', // Adjust URL as needed
            type: 'POST',
            data: {
                color: selectedColor,
                size: selectedSize, // Include size if applicable
            },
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
});



//cart-view-update cart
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

        // Get color and size values from hidden input fields
        var color = $(this).closest('tr').find('.prod-color').val();
        var size = $(this).closest('tr').find('.prod-size').val();

        var token = $('input[name=csrfmiddlewaretoken]').val();

        $.ajax({
            type: 'POST',
            url: '/update-cart-item/',
            data: {
                'product_id': productId,
                'quantity': quantity,
                'color': color,
                'size': size,
                'csrfmiddlewaretoken': token
            },
            success: function(response) {
                // Update the cart item display and recalculate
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
                    showToast('success', 'Cart item deleted successfully');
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
                    showToast('success', 'Cart cleared successfully');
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

//add-coupon in cart
$(document).ready(function(){
    $(document).on('click', '#apply-coupon', function(e) {
        e.preventDefault();
        let couponCode = $('#coupon-code').val();

        $.ajax({
            url: '/add-coupon/',  // Adjust the URL according to your URL configuration
            type: 'POST',
            data: {
                'coupon': couponCode,
                'csrfmiddlewaretoken': $('input[name=csrfmiddlewaretoken]').val()
            },
            success: function(response){
                if (response.status === 'success') {
                    showToast(response.type, response.message);  // You can customize this as per your need 
                    $('.cart-list-box').load(location.href + ' .cart-list-box'); // Refresh the page to update the cart details
                    $('.total-line').hide();
                  
                } else {
                    showToast(response.type, response.message);
                    $('.cart-list-box').load(location.href + ' .cart-list-box');
                    $('.total-line').hide();
                   
                }
            },
            error: function(xhr, errmsg, err) {
                alert('An error occurred while applying the coupon. Please try again.');
            }
        });
    });
});


 // AJAX function to add product to wishlist
 $(document).on('click', '.wishlist-btn', function(e) {
    e.preventDefault();
    var productId = $(this).data('product-id');
    $.ajax({
        url: '/add-to-wishlist/' + productId + '/',
        type: 'POST',
        dataType: 'json',
        success: function(response) {
            showToast(response.type, response.message);
            if (response.type === 'success') {
                $('#wishlist-container').load(location.href + ' #wishlist-container');
            }
        },
        error: function(xhr, status, error) {
            showToast('warning', 'You need to login first !');
        }
    });
});

 // AJAX function to remove product to wishlist
 $(document).ready(function() {
    $(document).on('click', '.wishlistremove', function(e) {
        event.preventDefault();

        // Get the product ID from the data-product-id attribute
        var productId = $(this).data('product-id');
        console.log(productId)
        // Get CSRF token
        
        
        // Make AJAX call to delete the product from wishlist
        $.ajax({
            type: "POST",
            url: "/delete-wishlist-product/" + productId + "/",
            success: function(response) {
                showToast(response.type, response.message);
                if (response.type === 'success') {
                    $('#wishlist-item').load(location.href + ' #wishlist-item');
                    $('#wishlist-container').load(location.href + ' #wishlist-container');
                }
            },
            error: function(xhr, status, error) {
                // Handle error response
                console.error('AJAX request failed:', error);
            }
        });
    });
});



// coupon apply button js
$(document).ready(function() {
    // Hide the total line initially
    $('.total-line').hide();

    // Toggle the visibility of the total line when the link is clicked
    $('.link-forward').click(function() {
        $('.total-line').toggle();
    });
});

// place-cod-order functionality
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
        // Get the grand total value
        var grandTotal = Math.round(parseFloat($('#finalAmount').val()));
        var csrfToken = $('input[name="csrfmiddlewaretoken"]').val();
        var paymentMethod = $('input[name="payment"]:checked').val();  // Fetch CSRF token from the page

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
                    if (response.redirect_url) {
                        window.location.href = response.redirect_url;
                    } else {
                        showToast('warning', 'Your Order Has Been Cancelled !');
                    }
                }
            });
        }
    });
});


// radiobutton show in payment system
document.addEventListener('DOMContentLoaded', (event) => {
    const cashOnDeliveryRadio = document.getElementById('cod');
    const bankCreditCardRadio = document.getElementById('bank');
    const paypalRadio = document.getElementById('paypal');
    const submitOrderButton = document.getElementById('submit-order-btn');
    const checkoutButton = document.getElementById('checkout-button');

    function updateButtonVisibility() {
        if (cashOnDeliveryRadio.checked) {
            submitOrderButton.style.display = 'block';
            checkoutButton.style.display = 'none';
        } else if (bankCreditCardRadio.checked || paypalRadio.checked) {
            submitOrderButton.style.display = 'none';
            checkoutButton.style.display = 'block';
        } else {
            submitOrderButton.style.display = 'block';
            checkoutButton.style.display = 'none';
        }
    }

    // Add event listeners to radio buttons
    cashOnDeliveryRadio.addEventListener('change', updateButtonVisibility);
    bankCreditCardRadio.addEventListener('change', updateButtonVisibility);
    paypalRadio.addEventListener('change', updateButtonVisibility);

    // Initial button visibility based on initial radio button state
    updateButtonVisibility();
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

// submit review
$(document).ready(function() {
    // Capture the rating click
    $(document).on('click', '.btn-rating', function(e) {
        event.preventDefault();
        var ratingValue = $(this).data("value");
        $("#rating-input").val(ratingValue); // Set the hidden input value
    });

    $("#review_form").submit(function(event) {
        event.preventDefault(); // Prevent the default form submission

        // Get the selected rating value
        var rating = $("#rating-input").val();
        
        // Get the comment value
        var comment = $("#txt-comment").val();
        
        // Print the values to console
        console.log('Rating:', rating);
        console.log('Comment:', comment);
        
       // Optionally, you can send the data via AJAX as well
        $.ajax({
            type: "POST",
            url: $(this).attr("action"),
            data: $(this).serialize(),
            success: function(response) {
                // Handle success response
                console.log(response);
                // Optionally update the UI or provide feedback to the user
                $("#review_section").load(location.href + " #review_section>*", "");
            },
            error: function(xhr, status, error) {
                // Handle error response
                console.error(xhr.responseText);
            }
        });
    });
});

//review like/dislike
$(document).ready(function() {
    // Function to retrieve count from localStorage
    function getCount(reviewId, type) {
        var key = type + '-' + reviewId;
        var count = localStorage.getItem(key);
        return count ? parseInt(count) : 0;
    }

    // Function to update count in localStorage
    function updateCount(reviewId, type, count) {
        var key = type + '-' + reviewId;
        localStorage.setItem(key, count);
    }

    // Click event handler
    $(document).on('click', '.btn-act', function(e) {
        e.preventDefault();
        var reviewId = $(this).data('review-id');
        var type = $(this).data('type');
        var $countElement = $(this).find('.like-count, .dislike-count'); // Find the count element
        
        // Increment the count in the UI
        var count = getCount(reviewId, type) + 1;
        $countElement.text(count);

        // Update the count in localStorage
        updateCount(reviewId, type, count);
    });

    // Initialize counts from localStorage on page load
    $(document).on('click', '.btn-act', function(e) {
        e.preventDefault();
        var reviewId = $(this).data('review-id');
        var type = $(this).data('type');
        var $countElement = $(this).find('.like-count, .dislike-count'); // Find the count element
        var count = getCount(reviewId, type);
        $countElement.text(count);
    });
});




// crop profile image js
const fileInput = document.getElementById('file-input'); // Check ID
const cropperImage = document.getElementById('cropper-image'); // Check ID
const profileImage = document.getElementById('profile-image'); // Check ID
const modal = document.getElementById('modal'); // Check ID
let cropper;

fileInput.addEventListener('change', function(event) {
  const file = event.target.files[0];
  if (file) {
    const reader = new FileReader();
    reader.onload = function(e) {
      cropperImage.src = e.target.result;
      modal.style.display = 'block';
      cropper = new Cropper(cropperImage, {
        aspectRatio: 1,
        viewMode: 1,
        autoCropArea: 1
      });
    };
    reader.readAsDataURL(file);
  }
});

document.getElementById('crop-button').addEventListener('click', function() {
  const canvas = cropper.getCroppedCanvas({
    width: 240,
    height: 240,
  });
  const croppedImageURL = canvas.toDataURL();

  // Update the profile image source with the cropped image URL
  profileImage.src = croppedImageURL;

  modal.style.display = 'none';
  cropper.destroy();
});

window.onclick = function(event) {
  if (event.target == modal) {
    modal.style.display = "none";
    cropper.destroy();
  }
};


// ajax for updating profile

$(document).ready(function() {
    const fileInput = $('#file-input');
    const profileImage = $('#profile-image');
    const updateButton = $('#update-button');

    fileInput.change(function(event) {
        const selectedFile = event.target.files[0];
        if (selectedFile) {
            if (!selectedFile.type.match('image.*')) {
                alert("Please select an image file!");
                return;
            }
            const reader = new FileReader();
            reader.onload = function(e) {
                profileImage.attr('src', e.target.result);
            };
            reader.readAsDataURL(selectedFile);
        }
    });

    updateButton.click(function(e) {
        e.preventDefault();
        
        const profileImageSrc = profileImage.attr('src');
        console.log("Profile Image URL:", profileImageSrc);

        // Capture all form fields
        const firstName = $('#first_name').val();
        const lastName = $('#last_name').val();
        const phone = $('#phone').val();
        const address = $('#address').val();
        const city = $('#city').val();
        const state = $('#state').val();
        const country = $('#country').val();
        const zip = $('#zip').val();

        // Send AJAX request with form data
        $.ajax({
            url: '/profile-update/', // Replace with your Django view URL
            type: 'POST',
            data: {
                first_name: firstName,
                last_name: lastName,
                phone: phone,
                address: address,
                city: city,
                state: state,
                country: country,
                zip: zip,
                profile_image: profileImageSrc
            },
            success: function(response) {
                console.log('Profile updated successfully:', response);
                if (response.status === 'success') {
                    // Reload the page
                    window.location.reload();
                }
            },
            error: function(xhr, status, error) {
                console.error('An error occurred while updating the profile:', error);
            }
        });
    });
});



