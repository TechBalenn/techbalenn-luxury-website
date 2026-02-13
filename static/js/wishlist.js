$('.remove-wishlist').click(function(){
    var id = $(this).attr("pid").toString();
    var eml = this
    $.ajax({
        type: "GET" ,
        url: "/removewishlist",
        data: {
            prod_id:id 
        },
        success: function(data){
            eml.parentNode.parentNode.remove()
        }
    })
})