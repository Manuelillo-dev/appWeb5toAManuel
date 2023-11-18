function eliminarProd(id){
    res=confirm("¿¿Estas seguro de eliminar el producto??"+id)
    if(res){
        location.assign("/eliminarProd/"+id);
    }
}
