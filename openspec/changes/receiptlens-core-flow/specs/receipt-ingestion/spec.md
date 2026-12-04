# Spec Delta

## Purpose

Accepts receipt images, stores them unchanged, detects Duplicates and starts processing, so that every Receipt can be traced to its source image.

## ADDED Requirements

### Requirement: ING-01 Receipt upload
The system SHALL accept one JPEG or PNG image per Receipt, store its bytes unchanged, and create a Receipt with a unique identifier and status `received`.

**Type:** functional.

#### Scenario: Valid image
- **WHEN** a user uploads a JPEG or PNG image within the configured size limit
- **THEN** the system stores the image and returns a new receipt identifier with status `received`

#### Scenario: Original image is kept
- **WHEN** the image of an existing Receipt is retrieved
- **THEN** its bytes are identical to the uploaded bytes

### Requirement: ING-02 Invalid uploads are rejected
The system SHALL reject an upload that is not a decodable JPEG or PNG image, or that exceeds the configured size limit, with a structured error and without creating a Receipt.

**Type:** functional.

#### Scenario: Unsupported file
- **WHEN** a user uploads a PDF
- **THEN** the system returns an unsupported-format error and no Receipt exists for it

#### Scenario: File too large
- **WHEN** a user uploads an image larger than the configured limit
- **THEN** the system returns a size-limit error and no Receipt exists for it

### Requirement: ING-03 Upload hand-off
The upload request SHALL return only after the image is stored and a processing job for the Receipt is queued. It SHALL NOT wait for Extraction. If storing the image or queuing the job fails, the system SHALL return a structured error and SHALL NOT create a Receipt. The current receipt status SHALL be available at any time.

**Type:** quality attribute (reliability, responsiveness).

#### Scenario: Upload does not wait for Extraction
- **WHEN** an upload is accepted
- **THEN** the receipt identifier is returned with status `received` once the job is queued, without waiting for Extraction to finish

#### Scenario: Queue unavailable
- **WHEN** the image is stored but the processing job cannot be queued
- **THEN** the system returns a structured error, no Receipt exists for the upload, and the user can upload it again

#### Scenario: Status query
- **WHEN** a user requests a Receipt that is still being processed
- **THEN** the system returns status `received`

### Requirement: ING-04 Processing is safe to repeat
The system SHALL NOT create a second active posting when processing of the same Receipt is started more than once.

**Type:** quality attribute (reliability).

#### Scenario: Repeated delivery
- **WHEN** the same processing job is delivered twice
- **THEN** the Receipt has at most one active posting

### Requirement: ING-05 Duplicate detection
The system SHALL compute a SHA-256 content hash of the uploaded image bytes and SHALL mark the Receipt as a Duplicate when an earlier Receipt has the same hash. Detection SHALL NOT use AI.

**Type:** functional.

#### Scenario: Same file uploaded twice
- **WHEN** the same image bytes are uploaded a second time
- **THEN** the second Receipt is marked as a Duplicate and refers to the first

#### Scenario: Two photos of one receipt
- **WHEN** two different photos of the same paper receipt are uploaded
- **THEN** neither is marked as a Duplicate
