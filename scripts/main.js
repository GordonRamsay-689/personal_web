// Shared/globally used JS script. Used in all HTML files.

const SITE_TITLE = "Website"
const PAGE_TITLES = {"HOME": null}

function setTitle(page_name) 
{
    let title = SITE_TITLE;

    // PAGE_NAME is set in a script tag in each HTML file
    const page_title = PAGE_TITLES[PAGE_NAME] ; 
    if (page_title)
    {
        title += " <3 " + page_title;
    }
    
    document.querySelector('title').innerHTML = title;
    console.log(`Set title: ${title}`);
}