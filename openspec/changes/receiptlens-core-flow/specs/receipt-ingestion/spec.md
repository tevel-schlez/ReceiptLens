# Spec Delta

## Purpose

Accepts receipt images, stores them unchanged, detects Duplicates and starts processing, so that every Receipt can be traced to its source image.

## ADDED Requirements

### Requirement: Receipt upload
The system SHALL accept one JPEG or PNG image per Receipt, store its bytes unchanged, and create a Receipt with a unique identifier and status `received`.

#### Scenario: Valid image
- **WHEN** a user uploads a JPEG or PNG image within the configured size limit
- **THEN** the system stores the image and returns a new receipt identifier with status `received`

#### Scenario: Original image is kept
- **WHEN** the image of an existing Receipt is retrieved
- **THEN** its bytes are identical to the uploaded bytes

### Requirement: Invalid uploads are rejected
The system SHALL reject an upload that is not a decodable JPEG or PNG image, or that exceeds the configured size limit, with a structured error and without creating a Receipt.

#### Scenario: Unsupported file
- **WHEN** a user uploads a PDF
- **THEN** the system returns an unsupported-format error and no Receipt exists for it

#### Scenario: File too large
- **WHEN** a user uploads an image larger than the configured limit
- **THEN** the system returns a size-limit error and no Receipt exists for it

### Requirement: Asynchronous processing
The system SHALL process an uploaded Receipt asynchronously and SHALL make its current receipt status available at any time.

#### Scenario: Upload does not wait for Extraction
- **WHEN** an upload is accepted
- **THEN** the receipt identifier is returned without waiting for Extraction to finish

#### Scenario: Status query
- **WHEN** a user requests a Receipt that is still being processed
- **THEN** the system returns status `received`

### Requirement: Processing is safe to repeat
The system SHALL NOT create a second active posting when processing of the same Receipt is started more than once.

#### Scenario: Repeated delivery
- **WHEN** the same processing job is delivered twice
- **THEN** the Receipt has at most one active posting

### Requirement: Duplicate detection
The system SHALL compute a SHA-256 content hash of the uploaded image bytes and SHALL mark the Receipt as a Duplicate when an earlier Receipt has the same hash. Detection SHALL NOT use AI.

#### Scenario: Same file uploaded twice
- **WHEN** the same image bytes are uploaded a second time
- **THEN** the second Receipt is marked as a Duplicate and refers to the first

#### Scenario: Two photos of one receipt
- **WHEN** two different photos of the same paper receipt are uploaded
- **THEN** neither is marked as a Duplicate
