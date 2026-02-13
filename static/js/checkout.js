$(document).ready(function () {
    $('.payWithRazorpay').click(function (e) {
        e.preventDefault();

        var name = $("[name='name']").val();
        var state = $("[name='state']").val();
        var country = $("[name='country']").val();
        var locality = $("[name='locality']").val();
        var zipcode = $("[name='zipcode']").val();
        var phone = $("[name='phone']").val();
        var city = $("[name='city']").val();
        var token = $("[name='csrfmiddlewaretoken']").val();
        

        if(name =="" | locality =="" | state =="" | country =="" | zipcode =="" | phone =="" | city ==""){
            swal("Alert!", "All field are mandetory!", "error");
            return false;
        }
        else
        {
            $.ajax({
                method: "GET" ,
                url: "/proceed-to-pay",
                success: function(response){
                    var options = {
                        "key": "rzp_test_QtOqEmGJTQNo1A",
                        "amount": response.total_price* 100, 
                        "currency": "INR",
                        "name": "nikammo Fashion",
                        "description": "Thank you for buying with us.",
                        "image": "/static/assets/png.in.png",
                        "handler": function (responseb){
                            data = {
                                "name": name,
                                "state": state,
                                "country": country,
                                "locality": locality,
                                "zipcode": zipcode,
                                "phone": phone,
                                "city": city,
                                "payment_id": responseb.razorpay_payment_id,
                                "payment_mode": "Paid by razorpay",
                                csrfmiddlewaretoken: token,
                            }
                            $.ajax({
                                method: "POST" ,
                                url: "/place-order/",
                                data: data,
                                success: function(responsec){    
                                    swal("woohhh!", responsec.status , "success").then((value) => {
                                        window.location.href = '/my-order'
                                    })                        
                                }
                            });
                        },
                        "prefill": {
                            "name": name,
                            "email": "nikammo.com@gmail.com",
                            "contact": "8972517617"
                        },
                        "theme": {
                            "color": "#f1f2f6"
                        }
                    };
                    var rzp1 = new Razorpay(options);
                    rzp1.open();
                }
            })
            
        }

        
    });
});