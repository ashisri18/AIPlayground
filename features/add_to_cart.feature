Feature: Buying a top rated laptop under ₹200,000 during the Big Billion Sale

  Background:
    Given the user has a valid account
    And the user is on the login page

  Scenario: Login to the e-commerce application
    When the user enters username "user@example.com" and password "Password123"
    And the user clicks the login button
    Then the user should be logged in and redirected to the homepage

  Scenario: Search for a top rated laptop under two lakh and add it to the cart
    When the user searches for "top rated laptop under 200000"
    Then the search results should display laptops priced below 200000
    And the top rated laptop should be listed
    When the user selects the top rated laptop
    And clicks "Add to Cart"
    Then the cart should contain the selected laptop with the correct price
    And the cart should display a Big Billion Sale badge for the item
