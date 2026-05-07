# backend/apps/billing/managers.py
from django.db import models
from django.db.models import Sum


class RABillItemManager(models.Manager):
    def get_cumulative_qty(self, work_order_id, mb_item_id, exclude_bill_id=None):
        """
        Calculates the total quantity billed for a specific MB item
        across all previous RA bills for the same work order.

        FIX: Uses actual model field names:
          - ra_bill__work_order_id (not ra_bill__winning_bid_id)
          - mb_item_id (not boq_item_id)
          - quantity (not current_qty)
        """
        qs = self.get_queryset().filter(
            ra_bill__work_order_id=work_order_id,
            mb_item_id=mb_item_id,
        )
        if exclude_bill_id:
            qs = qs.exclude(ra_bill_id=exclude_bill_id)

        result = qs.aggregate(total=Sum("quantity"))
        return result["total"] or 0
