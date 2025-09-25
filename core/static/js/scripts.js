// core/static/js/scripts.js
document.addEventListener('DOMContentLoaded', function() {
    // Toggle like button
    const likeButtons = document.querySelectorAll('.post-action:nth-child(1)');
    likeButtons.forEach(button => {
        button.addEventListener('click', function() {
            const icon = this.querySelector('i');
            if (icon.classList.contains('far')) {
                icon.classList.remove('far');
                icon.classList.add('fas');
                icon.style.color = '#1877f2';
            } else {
                icon.classList.remove('fas');
                icon.classList.add('far');
                icon.style.color = '';
            }
        });
    });
    
    // Simulate post creation
    const postInput = document.querySelector('.create-post-input input');
    postInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter' && this.value.trim() !== '') {
            // Create new post element
            const newPost = document.createElement('div');
            newPost.className = 'post';
            newPost.innerHTML = `
                <div class="post-header">
                    <div class="profile-pic">
                        <img src="/api/placeholder/40/40" alt="Profile">
                    </div>
                    <div class="post-info">
                        <div class="post-author">You</div>
                        <div class="post-time">Just now · <i class="fas fa-globe-americas"></i></div>
                    </div>
                </div>
                <div class="post-content">
                    <p>${this.value}</p>
                </div>
                <div class="post-stats">
                    <div>0</div>
                    <div>0 comments · 0 shares</div>
                </div>
                <div class="post-actions">
                    <div class="post-action">
                        <i class="far fa-thumbs-up"></i>
                        <span>Like</span>
                    </div>
                    <div class="post-action">
                        <i class="far fa-comment"></i>
                        <span>Comment</span>
                    </div>
                    <div class="post-action">
                        <i class="far fa-share-square"></i>
                        <span>Share</span>
                    </div>
                </div>
            `;
            
            // Insert new post at the beginning of the content area (after create post box)
            const content = document.querySelector('.content');
            content.insertBefore(newPost, document.querySelector('.create-post').nextSibling);
            
            // Clear input
            this.value = '';
            
            // Add event listener to like button on new post
            const newLikeButton = newPost.querySelector('.post-action:nth-child(1)');
            newLikeButton.addEventListener('click', function() {
                const icon = this.querySelector('i');
                if (icon.classList.contains('far')) {
                    icon.classList.remove('far');
                    icon.classList.add('fas');
                    icon.style.color = '#1877f2';
                } else {
                    icon.classList.remove('fas');
                    icon.classList.add('far');
                    icon.style.color = '';
                }
            });
        }
    });
    
    // Search functionality
    const searchInput = document.getElementById('searchInput');
    const searchResults = document.getElementById('searchResults');
    
    // Sample search data (in a real app, this would come from an API)
    const searchData = [
        { name: "John Smith", type: "Person", img: "/api/placeholder/32/32" },
        { name: "Sarah Johnson", type: "Person", img: "/api/placeholder/32/32" },
        { name: "Tech Community", type: "Group", img: "/api/placeholder/32/32" },
        { name: "Web Development", type: "Page", img: "/api/placeholder/32/32" },
        { name: "Photography Club", type: "Group", img: "/api/placeholder/32/32" },
        { name: "JavaScript Basics", type: "Event", img: "/api/placeholder/32/32" }
    ];
    
    searchInput.addEventListener('focus', function() {
        if (this.value.trim() !== '') {
            showSearchResults();
        }
    });
    
    searchInput.addEventListener('blur', function(e) {
        // Small delay to allow for clicking on search results
        setTimeout(() => {
            searchResults.classList.add('d-none');
        }, 200);
    });
    
    searchInput.addEventListener('input', function() {
        if (this.value.trim() === '') {
            searchResults.classList.add('d-none');
            return;
        }
        
        showSearchResults();
    });
    
    function showSearchResults() {
        const query = searchInput.value.toLowerCase();
        const filteredResults = searchData.filter(item => 
            item.name.toLowerCase().includes(query) || 
            item.type.toLowerCase().includes(query)
        );
        
        if (filteredResults.length > 0) {
            searchResults.classList.remove('d-none');
            renderSearchResults(filteredResults);
        } else {
            searchResults.innerHTML = '<div class="px-3 py-2 text-muted">No results found</div>';
            searchResults.classList.remove('d-none');
        }
    }
    
    function renderSearchResults(results) {
        searchResults.innerHTML = '';
        
        results.forEach(result => {
            const resultItem = document.createElement('div');
            resultItem.className = 'search-result-item';
            resultItem.innerHTML = `
                <div class="me-2" style="width: 32px; height: 32px; border-radius: 50%; overflow: hidden;">
                    <img src="${result.img}" alt="${result.name}" style="width: 100%; height: 100%; object-fit: cover;">
                </div>
                <div>
                    <div class="fw-bold">${result.name}</div>
                    <div class="small text-muted">${result.type}</div>
                </div>
            `;
            
            resultItem.addEventListener('click', function() {
                // In a real app, this would navigate to the profile/page
                alert(`You clicked on ${result.name}`);
                searchResults.classList.add('d-none');
            });
            
            searchResults.appendChild(resultItem);
        });
    }
    
    // Dropdown functionality
    const dropdownToggle = document.getElementById('profileDropdown');
    if (dropdownToggle) {
        const dropdownMenu = dropdownToggle.nextElementSibling;
        
        dropdownToggle.addEventListener('click', function(e) {
            e.preventDefault();
            dropdownMenu.classList.toggle('show');
        });
        
        // Close dropdown when clicking outside
        document.addEventListener('click', function(e) {
            if (!dropdownToggle.contains(e.target) && !dropdownMenu.contains(e.target)) {
                dropdownMenu.classList.remove('show');
            }
        });
    }
    
    // Active state for navigation tabs
    const navLinks = document.querySelectorAll('.navbar-nav .nav-link');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            navLinks.forEach(l => l.classList.remove('active'));
            this.classList.add('active');
        });
    });
    
    // Add active class to home by default
    const homeLink = document.querySelector('.navbar-nav .nav-link');
    if (homeLink) {
        homeLink.classList.add('active');
    }
});