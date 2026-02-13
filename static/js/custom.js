$(document).ready(function () {
    // increse product quantity in product detail page
    $('.increase').click(function (e) {
        e.preventDefault();

        var inc_value = $(this).closest('.product_data').find('.qty-input').val();
        var value = parseInt(inc_value,10);
        value = isNaN(value) ? 0 : value;
        if(value < 20)
        {
            value++;
            $(this).closest('.product_data').find('.qty-input').val(value);
        }
    });
    // end

    // decrese product quantity in product detail page
    $('.decrease').click(function (e) {
        e.preventDefault();

        var dec_value = $(this).closest('.product_data').find('.qty-input').val();
        var value = parseInt(dec_value,10);
        value = isNaN(value) ? 0 : value;
        if(value > 1)
        {
            value--;
            $(this).closest('.product_data').find('.qty-input').val(value);
        }
    });

    // end

    // add to cart
    $("#addtocartbtn").on('click',function() {
        var _productId=$("#prod_id").val();
        var _prodsize=$("#prod_size").val();
        var _prodprice=$("#prod_price").val();
        var _qty=$("#productQty").val();
        var token = $('input[name=csrfmiddlewaretoken]').val();
        $.ajax({
            method: "POST",
            url: "/add-to-cart/",
            data: {
                'product_id':_productId,
                'product_size':_prodsize,
                'product_price':_prodprice,
                'product_qty':_qty,
                csrfmiddlewaretoken:token,
            },
            success: function (response){
                alertify.success(response)
            }
        });
    });
    // end


    
});
