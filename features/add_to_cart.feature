Feature: Login and Purchase Laptop
  As a user
  I want to login, search and purchase a top rated laptop
  So that I can buy it during the Big Billion Sale

Scenario: Login and Add Top Rated Laptop to Cart
  Given the user is on the login page
  When the user enters valid credentials and logs in
  And the user searches for a top rated laptop under two lakh
  Then the laptop should be displayed in search results
  And the user can add this product to the cart