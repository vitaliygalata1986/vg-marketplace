> Adapted by VG WordPress Toolkit on 2026-12-14. Selected sections for version-aware use. [Source](https://github.com/Lonsdale201/wp-agent-skills/blob/7eac3b10c3b5ace12908c3616d3b3b985942d771/theme-development/classic-template-hierarchy/SKILL.md) · MIT

# Choosing the PHP template

These examples target WordPress 7.1. Match the project minimum, text domain and file layout.

## Child Theme Lookup

`locate_template()` searches:

1. Active stylesheet directory, usually child theme.
2. Parent template directory, when a child theme is active.
3. `wp-includes/theme-compat/` fallback for a few legacy files.

This means a child theme can override a parent template by adding the same relative file path.

## Main Template Files

| Request | Preferred classic files |
|---|---|
| Site front page | `front-page.php`, then the matching page/home flow, then `index.php` |
| Blog posts index | `home.php`, then `index.php` |
| Static page | custom page template, `page-{slug}.php`, `page-{id}.php`, `page.php`, `singular.php`, `index.php` |
| Single post/CPT | custom post template, `single-{post_type}-{slug}.php`, `single-{post_type}.php`, `single.php`, `singular.php`, `index.php` |
| CPT archive | `archive-{post_type}.php`, `archive.php`, `index.php` |
| Generic archive | `archive.php`, `index.php` |
| Category | `category-{slug}.php`, `category-{id}.php`, `category.php`, `archive.php`, `index.php` |
| Tag | `tag-{slug}.php`, `tag-{id}.php`, `tag.php`, `archive.php`, `index.php` |
| Custom taxonomy | `taxonomy-{taxonomy}-{term}.php`, `taxonomy-{taxonomy}.php`, `taxonomy.php`, `archive.php`, `index.php` |
| Author | `author-{nicename}.php`, `author-{id}.php`, `author.php`, `archive.php`, `index.php` |
| Date | `date.php`, `archive.php`, `index.php` |
| Search | `search.php`, `index.php` |
| 404 | `404.php`, `index.php` |
| Attachment | `{mime_type}-{sub_type}.php`, `{sub_type}.php`, `{mime_type}.php`, `attachment.php`, `singular.php`, `index.php` |

`front-page.php` is special: it wins for the site front page whether the front page is a static page or the posts index.

`home.php` is the blog posts index, not the homepage in every configuration.

## Template Responsibilities

| File | Responsibility |
|---|---|
| `index.php` | Final fallback. Should render a valid loop and no-results state. |
| `header.php` | Doctype, `<html>`, `<head>`, `wp_head()`, opening `<body>`, `wp_body_open()`, site header. |
| `footer.php` | Site footer, `wp_footer()`, closing body/html. |
| `front-page.php` | Bespoke front page layout. |
| `home.php` | Blog posts index. |
| `page.php` | Static WordPress pages. Not posts, not archives. |
| `single.php` | Single posts and CPTs when no more specific single template exists. |
| `singular.php` | Shared fallback for pages/posts/attachments before `index.php`. |
| `archive.php` | Shared fallback for taxonomy/date/author/post type archives. |
| `search.php` | Search results page. |
| `404.php` | Not-found response view; include search/navigation help. |
| `comments.php` | Comment list/form markup loaded by `comments_template()`. |
| `searchform.php` | Custom search form loaded by `get_search_form()`. |

## Thin Template Pattern

Keep top-level templates small. Let template parts carry repeated post markup.

```php
<?php
/**
 * Main fallback template.
 *
 * @package MyTheme
 */

get_header();
?>

<main id="primary" class="site-main">
    <?php if ( have_posts() ) : ?>
        <?php
        while ( have_posts() ) :
            the_post();

            get_template_part(
                'template-parts/content',
                get_post_type(),
                array(
                    'show_excerpt' => is_archive() || is_search(),
                )
            );
        endwhile;

        the_posts_pagination();
        ?>
    <?php else : ?>
        <?php get_template_part( 'template-parts/content', 'none' ); ?>
    <?php endif; ?>
</main>

<?php
get_footer();
```

`get_template_part( $slug, $name, $args )` searches `{$slug}-{$name}.php`, then `{$slug}.php`, and passes `$args` into the template. Use this instead of setting temporary globals for template parts.

## Custom Page Templates

WordPress scans PHP files in the theme root and one directory deep for `Template Name`.
In WordPress 7.1, `WP_Theme::get_post_templates()` parses `Template Name` and
`Template Post Type` through `get_file_data()`. Keep both headers within the
first 8 KB of the file and use normal header-comment syntax; do not generate
them dynamically or place a large preamble before them.

```php
<?php
/**
 * Template Name: Landing Page
 * Template Post Type: page
 *
 * @package MyTheme
 */

get_header();

while ( have_posts() ) :
    the_post();
    get_template_part( 'template-parts/content', 'landing' );
endwhile;

get_footer();
```

Put these in `page-templates/` when there are several. Do not create `page-about.php` for editor-selectable layouts; use a custom page template header.

## Safe Template Overrides

To override the selected template globally or conditionally:

```php
add_filter( 'template_include', 'mytheme_template_include' );

function mytheme_template_include( string $template ): string {
    if ( ! is_singular( 'event' ) ) {
        return $template;
    }

    $event_template = locate_template( array( 'single-event.php' ) );

    return $event_template ?: $template;
}
```

Never build a template path directly from `$_GET`, `$_POST`, route segments, or unvalidated meta. Use fixed candidate lists and `locate_template()`.
