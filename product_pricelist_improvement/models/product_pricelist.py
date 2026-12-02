from odoo import fields, models, api, _

class ProductPricelist(models.Model):
    _inherit = "product.pricelist"

    product_price_history_ids = fields.One2many(
        "product.price.history", "pricelist_id", string="Historial"
    )

    def action_update_cost(self):
        """Actualizar los costos en las líneas aplicables y registrar historial"""
        for pricelist in self:
            applicable_items = pricelist.item_ids.filtered(
                lambda i: i.applied_on in ("0_product_variant", "1_product")
            )

            for item in applicable_items:
                previous_cost = item.standard_price
                new_cost = 0.0
                previous_price = item.fixed_price 
                new_price = previous_price  # lo dejo con el mismo precio ya que al utilizar el boton no se cambia el precio

                if item.product_id:
                    new_cost = item.product_id.standard_price
                elif item.product_tmpl_id:
                    variant = item.product_tmpl_id.product_variant_ids[:1]
                    new_cost = variant.standard_price if variant else 0.0

                if not fields.Float.is_zero(
                    new_cost - previous_cost, precision_digits=2
                ):
                    item.standard_price = new_cost
                    item._create_history_record(
                        previous_cost,
                        new_cost,
                        previous_price,
                        new_price,
                        "manual",
                    )

    def action_update_prices(self):
        """Actualizar precios en presupuestos abiertos"""
        today = fields.Date.today()
        updated_orders = 0
        for pricelist in self:
            sale_orders = self.env["sale.order"].search(
                [
                    ("state", "in", ["draft", "sent"]),
                    ("pricelist_id", "=", pricelist.id),
                    "|",
                    ("validity_date", "=", False),
                    ("validity_date", ">=", today),
                ]
            )
            for order in sale_orders:
                order.action_update_prices()

            if sale_orders:
                msg = _(
                    "Se aplicó actualización en las cotizaciones que contienen la lista de precios: %s"
                ) % pricelist.display_name
    
                pricelist.message_post(body=msg)
                updated_orders += len(sale_orders)
                
        if not updated_orders:
            return {
                    "type": "ir.actions.client",
                    "tag": "display_notification",
                    "params": {
                        "title": _("Actualización de precios"),
                        "message": _("No se encontraron cotizaciones en estado borrador o enviado para la lista de precios: %s") % pricelist.name,
                        "type": "warning",
                        "sticky": False,
                    },
                }

        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": _("Actualización de precios"),
                "message": _("Las cotizaciones fueron actualizadas correctamente."),
                "type": "success",
                "sticky": False,
            },
        }
        
