def generate_seo_content(product_data):
    """
    Generate SEO content using local templates.
    No external API calls are made.
    """

    brand = product_data["brand"]
    product_name = product_data["product_name"]
    product_type = product_data["product_type"]
    target_market = product_data["target_market"]
    interface = product_data["interface"]
    capacities = product_data["capacities"]
    primary_keyword = product_data["primary_keyword"]
    secondary_keywords = product_data["secondary_keywords"]
    target_audience = product_data["target_audience"]
    article_length = product_data["article_length"]
    product_notes = product_data["product_notes"]

    capacity_text = ", ".join(capacities) if capacities else "Capacity options to be confirmed"

    keyword_list = [
        keyword.strip()
        for keyword in secondary_keywords.split(",")
        if keyword.strip()
    ]

    secondary_keyword_text = ", ".join(keyword_list)

    seo_title = (
        f"{brand} {product_name} | {interface} Storage Solutions"
    )

    meta_description = (
        f"Explore {brand} {product_name} for {target_audience.lower()} "
        f"in {target_market}. Available capacity options: {capacity_text}. "
        f"Contact us for bulk inquiries."
    )

    article = f"""
# {brand} {product_name}: A Practical Storage Solution for B2B Buyers

## Introduction

Choosing the right storage product is an important consideration for businesses
that need reliable and practical data storage options. The {primary_keyword}
market serves a wide range of customers, including distributors, wholesalers,
importers, and corporate purchasing teams.

{brand} introduces its {product_name} as a product concept for business buyers
looking for flexible USB storage options. This article introduces the product
category, available capacity options, and key considerations when evaluating
USB storage products for business purchasing.

## Product Overview

The {brand} {product_name} is designed around the {interface} interface.
USB flash drives are commonly used for file transfer, document distribution,
business presentations, and general-purpose portable storage.

For buyers in the {target_market} market, selecting an appropriate product
requires consideration of storage capacity, interface compatibility,
product specifications, and supplier capabilities.

## Available Storage Capacities

Different business applications require different storage capacities.
The planned capacity options for this product include:

{chr(10).join(f"- {capacity}" for capacity in capacities) if capacities else "- Capacity options to be confirmed"}

A range of capacity options can help distributors and wholesalers serve
customers with different storage requirements. Buyers should confirm the
actual available configurations with the supplier before placing an order.

## USB 3.0 Interface and Compatibility

The {interface} interface is an important product consideration.
When evaluating USB storage products, buyers should check compatibility
with their computers, operating systems, and existing USB ports.

Actual transfer performance depends on the specific hardware design,
flash memory components, controller, host device, and other operating
conditions. Read and write speeds for this product have not yet been
confirmed and should be verified with the supplier.

## Applications for Business Buyers

USB flash drives can support a variety of business scenarios, including:

- Corporate document distribution
- Training and presentation materials
- Promotional and event materials
- General file transfer
- Retail and wholesale distribution

The appropriate capacity and configuration depend on the intended
application and purchasing requirements.

## What B2B Buyers Should Confirm Before Ordering

Before selecting a USB flash drive supplier, business buyers should
review several important details:

1. Available storage capacities and configurations.
2. Confirmed read and write performance.
3. Product dimensions and physical materials.
4. Warranty terms and after-sales support.
5. Applicable certifications and compliance documentation.
6. Minimum order quantity and production lead time.
7. Packaging and customization options.

These details should be confirmed directly with the supplier.
Specifications that have not been verified should not be treated as
established product features.

## Why Consider a B2B USB Storage Supplier?

For importers, distributors, and wholesalers, supplier communication
is an important part of the purchasing process. Clear product information,
consistent specifications, and responsive support can help buyers evaluate
whether a product is suitable for their target market.

The {brand} {product_name} demo listing is intended to provide a starting
point for discussing product requirements and potential business orders.

## Frequently Asked Questions

### What capacities are available?

The planned capacity options are {capacity_text}. Final availability
should be confirmed with the supplier.

### Does this product support USB 3.0?

The product is listed with a {interface} interface. Buyers should confirm
the final product configuration before ordering.

### What is the read and write speed?

The read and write speeds have not yet been confirmed. Please contact
the supplier for verified performance specifications.

### Is the product suitable for wholesale orders?

The product concept is intended for B2B buyers, including importers,
distributors, and wholesalers. Minimum order quantities and wholesale
terms need to be confirmed.

### Does the product have CE, FCC, or RoHS certification?

Certification status has not yet been confirmed. Please request the
relevant documentation from the supplier.

## Conclusion

The {brand} {product_name} provides a starting point for businesses
exploring portable USB storage products. With planned capacity options
and a {interface} interface, it can be evaluated for a variety of
business purchasing scenarios.

B2B buyers are encouraged to confirm product specifications, pricing,
availability, certifications, and order requirements before making
purchasing decisions.

## Call to Action

Interested in the {brand} {product_name} for your business?

Contact our team to discuss capacity options, product specifications,
bulk purchasing requirements, and potential cooperation.
"""

    return {
        "seo_title": seo_title,
        "meta_description": meta_description,
        "primary_keyword": primary_keyword,
        "secondary_keywords": secondary_keyword_text,
        "article": article,
        "article_length": article_length,
        "product_notes": product_notes
    }