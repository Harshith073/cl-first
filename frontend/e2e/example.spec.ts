import { test, expect } from '@playwright/test';

test.describe('Smart Budgeting App', () => {
  test('homepage should load', async ({ page }) => {
    await page.goto('/');
    await expect(page).toHaveTitle(/Smart Budgeting/i);
  });

  test('should navigate to login page', async ({ page }) => {
    await page.goto('/');
    await page.click('text=Login');
    await expect(page).toHaveURL(/.*login/);
  });

  test('should show register page', async ({ page }) => {
    await page.goto('/register');
    await expect(page.locator('text=Register')).toBeVisible();
  });
});

test.describe('Accessibility', () => {
  test('homepage should be accessible', async ({ page }) => {
    await page.goto('/');
    // Add accessibility testing with @axe-core/playwright
  });
});
