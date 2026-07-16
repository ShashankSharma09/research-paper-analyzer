describe('Proposal Upload Flow', () => {
  beforeEach(() => {
    // We would normally intercept API calls here or setup the auth token in localStorage
    cy.window().then((win) => {
      win.localStorage.setItem('token', 'mock_jwt_token');
      win.localStorage.setItem('role', 'researcher');
    });
    cy.visit('/upload');
  });

  it('successfully uploads a document and transitions to processing', () => {
    // Assert we are on the upload page
    cy.contains('Submit Proposal').should('be.visible');

    // Attach file (Requires cypress-file-upload plugin if not using simple triggers)
    // We mock the state change trigger to test the UI flow
    cy.get('input[type="file"]').selectFile({
      contents: Cypress.Buffer.from('dummy file content'),
      fileName: 'test_proposal.pdf',
      mimeType: 'application/pdf',
    }, { force: true });

    cy.contains('Selected: test_proposal.pdf').should('be.visible');

    // Click upload
    cy.contains('Start Upload & Processing').click();

    // Verify uploading state triggers
    cy.contains('Uploading...').should('be.visible');

    // Wait for mock processing to trigger
    // Based on our UI implementation, this takes ~2.5 seconds
    cy.contains('Processing Document', { timeout: 5000 }).should('be.visible');

    // Wait for completion
    cy.contains('Analysis Complete', { timeout: 6000 }).should('be.visible');
  });
});
