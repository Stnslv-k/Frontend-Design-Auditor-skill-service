# WordPress, ACF and WooCommerce

Use only relevant rows. Label evidence as rendered, source-confirmed or unverified. Do not infer a plugin, version or backend bug solely from appearance.

- WordPress: compare home, page, archive, search/no results, single post and 404. Check navigation depth, responsive embeds, long titles, missing featured media, pagination, logged-in admin bar only with permission. Locate classic or block themes, child overrides, template parts, theme.json and CSS enqueue order. Compare editor and public view if available. Avoid core/vendor edits.
- ACF: trace each issue from rendered markup to template and field keys. Test missing optional media, empty repeater, one row, long localized text and reordered flexible sections on fixtures. Preserve field names, JSON sync, conditional rendering, escaping, translation and preview. Avoid database/schema edits.
- Catalog: compare empty and populated result sets, filters, applied chips, sorting, pagination, stock status, variable price range, sale price labels, currency and tax context. Verify keyboard and touch access, image consistency and state persistence.
- Product: inspect gallery, variation availability/reset, stock, quantity, sale/regular price, sticky add-to-cart and visible feedback. Do not obscure options or notices. Check guest mobile with long product name.
- Cart and checkout: distinguish Blocks from classic shortcodes. Inspect line item changes, subtotal/shipping/discount/total, coupon feedback, guest vs login, field labels, address errors, delivery and payment choices. Check sticky controls against keyboard and consent. Exercise mutations only on authorized disposable test data. Stop before placing orders, sending mail or making payments.
- Preserve Woo hooks, AJAX fragments, Store API, nonces, payment fields, analytics, structured data and plugin notices. Check template overrides against installed versions when available. Confirm edits on non-shop pages too.
- Report one row per tested scenario, exact viewport and state, expected vs observed, affected template/block if confirmed, fix and repeatable acceptance test. Mark blocked checkout and untested private views explicitly.
