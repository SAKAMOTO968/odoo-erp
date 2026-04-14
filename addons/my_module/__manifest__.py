{
    "name"      : "My First Module",
    "version"   : "1.0",
    "summary"   : "โมดูลแรกของฉัน",
    "author"    : "My Name",
    "depends"   : ["base", "sale", "stock"],
    "data"      : [
        "security/ir.model.access.csv",
        "views/my_product_view.xml",
    ],
    "installable"   : True,
    "auto_install"  : False,
}