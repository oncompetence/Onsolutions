{
    "name": "Mejora de Lista de Precios",
    "summary": "Oncompetence Solutions",
    "description": "Mejora de Lista de Precios",
    "version": "18.0.1.1.0",
    "author": "Micaela Ortiz",
    "license": "AGPL-3",
    "depends": [
        "base",
        "stock",
        "sale",
        "sale_management",
        "account",
        "product",
        # Provee los campos margen_1..4 en product.pricelist.item y el override de
        # _compute_price que los aplica. product_pricelist_improvement ya los usaba
        # en _compute_final_price / @api.depends y en la vista de lista, pero la
        # dependencia no estaba declarada (riesgo de orden de carga).
        "pricelist_extend",
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/product_price_history_views.xml",
        "views/product_pricelist_views.xml",
        "views/pricelist_oncompetence_views.xml",
        "views/product_template_views.xml",
    ],
    'assets': {
        'web.assets_backend': [
            'product_pricelist_improvement/static/src/css/style.css',
        ],
    },
    "installable": True,
    "application": True,
    "auto_install": False,
}
