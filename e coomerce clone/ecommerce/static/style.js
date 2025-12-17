

function goTop(){
    window.scrollTo({
        top:0,
        behavior:"smooth"
    });
}

function gotodetails(id){
    window.location.href="/details/?id="+id;
    console.log(id)
}


