import pydantic
import typing_extensions


class V1AccountListResponseAutoReload(pydantic.BaseModel):
    """
    V1AccountListResponseAutoReload
    """

    model_config = pydantic.ConfigDict(
        arbitrary_types_allowed=True,
        populate_by_name=True,
    )

    status: typing_extensions.Literal[
        "active",
        "auto_reload_pending",
        "disabled",
        "payment_failed",
        "spending_limit_reached",
    ] = pydantic.Field(
        alias="status",
    )
    """
    State of Auto Reload on the account.
    - `disabled`: off or never set up.
    - `active`: on, with no refill processing or blocked.
    - `auto_reload_pending`: a refill is processing. Check again shortly.
    - `payment_failed`: the last refill failed and Auto Reload is paused. In [Developer Billing](https://magichour.ai/developer?tab=analytics-billing), update the payment method in Auto Reload and turn it back on.
    - `spending_limit_reached`: the monthly limit blocked the last refill.
    
    After an `insufficient_credits` rejection, resubmit the same request, including any `model` and `resolution` from the rejection, once `credits` covers its `credits_required`. If the rejection omits that field, estimate the same request first.
    """
