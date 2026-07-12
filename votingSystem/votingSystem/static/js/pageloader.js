document.addEventListener('DOMContentLoaded', function() {
  const voteLinks = document.querySelectorAll('.vote-link');

  voteLinks.forEach(link => {
      link.addEventListener('click', function(event) {
          event.preventDefault(); // Prevent default link behavior
          const url = this.getAttribute('href');
          pageLoader(url); // Call the pageLoader function
      });
  });

  function pageLoader(url) {
      // Show the loader
      document.getElementById("loader").style.display = "flex";

      // Disable all vote buttons to prevent multiple clicks
      const voteButtons = document.querySelectorAll('.vote-link');
      voteButtons.forEach(button => {
          button.disabled = true;
      });

      // Simulate a delay (for loading or fetching something)
      setTimeout(() => {
          // Redirect to the next page after delay
          window.location.href = url;
      }, 2000); // 2-second delay (adjust as needed)
  }
});