# From frame to editable content

Make one row per repeating component before deciding how many fields to create.

| Frame | Possible WordPress owner | Rendering and acceptance |
| --- | --- | --- |
| Shared header | Menu location and custom logo or a block template part | Desktop and mobile navigation, missing logo, keyboard focus |
| Hero | Page title, featured image, excerpt or an existing ACF Group | Responsive crop, original aspect ratio, optional CTA omitted when empty |
| Latest posts | Main archive query or a bounded secondary query | Card template part or Query Loop, pagination and no results |
| Reorderable sections | Native editor patterns or available ACF PRO layouts | Allowed layouts only, duplicated sections and long translations |
| Product grid | WooCommerce collection or public product API | Visibility, prices, stock and responsive cards |

Record design pixels, type family, weight, line height, container width, spacing, crop, decorative assets and mobile differences. Reuse design tokens in the existing stylesheet or theme.json. Keep content editable in the intended admin screen. Avoid building a second content system for a static decoration.

Compare equivalent data and viewport size. Measure header height, text wrapping, image bounds and vertical rhythm. Confirm that removing a field does not leave an empty wrapper or inaccessible action.
