# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/hashicorp/vault/api

%global go_submodules %{expand:
github.com/hashicorp/vault/api 1.23.0
github.com/hashicorp/vault/api/auth/approle 0.12.0
github.com/hashicorp/vault/api/auth/aws 0.12.0
github.com/hashicorp/vault/api/auth/azure 0.11.0
github.com/hashicorp/vault/api/auth/gcp 0.12.0
github.com/hashicorp/vault/api/auth/kubernetes 0.12.0
github.com/hashicorp/vault/api/auth/ldap 0.12.0
github.com/hashicorp/vault/api/auth/userpass 0.12.0
github.com/hashicorp/vault/api/auth/cert 0+git20261213.d430306
}

Name:           go-github-hashicorp-vault
Version:        1.23.0
Release:        %autorelease
Summary:        Go client library for HashiCorp Vault
License:        MPL-2.0
URL:            https://github.com/hashicorp/vault
# Module: github.com/hashicorp/vault/api@v1.23.0
#!RemoteAsset:  sha256:475fa3034ee78afd44ea82a1098424b172672bba26b10a3d8dd636cdefaa077b
Source0:        https://proxy.golang.org/github.com/hashicorp/vault/api/@v/v1.23.0.zip#/module-0-v1.23.0.zip
# Module: github.com/hashicorp/vault/api/auth/approle@v0.12.0
#!RemoteAsset:  sha256:aafa2e0c12b49a86246228824aeec167c9378ae5ed8696809cfb781bf90ff022
Source1:        https://proxy.golang.org/github.com/hashicorp/vault/api/auth/approle/@v/v0.12.0.zip#/module-1-v0.12.0.zip
# Module: github.com/hashicorp/vault/api/auth/aws@v0.12.0
#!RemoteAsset:  sha256:78168c0d985f511cb6491f4f7984b57d4c6c0823239acabd4d4b10890be28a13
Source2:        https://proxy.golang.org/github.com/hashicorp/vault/api/auth/aws/@v/v0.12.0.zip#/module-2-v0.12.0.zip
# Module: github.com/hashicorp/vault/api/auth/azure@v0.11.0
#!RemoteAsset:  sha256:c64b690e796a07f3a3b153a6f84f0f352ded854a94fcfab44db4c02b606c0f8c
Source3:        https://proxy.golang.org/github.com/hashicorp/vault/api/auth/azure/@v/v0.11.0.zip#/module-3-v0.11.0.zip
# Module: github.com/hashicorp/vault/api/auth/gcp@v0.12.0
#!RemoteAsset:  sha256:25e7b788402a477f9d71b7a5248ba33904a648da9cc681c9ccc5281b8f67d00a
Source4:        https://proxy.golang.org/github.com/hashicorp/vault/api/auth/gcp/@v/v0.12.0.zip#/module-4-v0.12.0.zip
# Module: github.com/hashicorp/vault/api/auth/kubernetes@v0.12.0
#!RemoteAsset:  sha256:96a46059b56ba048ce24e45de836babfe8b1621972c63ebb65ba5fd961313017
Source5:        https://proxy.golang.org/github.com/hashicorp/vault/api/auth/kubernetes/@v/v0.12.0.zip#/module-5-v0.12.0.zip
# Module: github.com/hashicorp/vault/api/auth/ldap@v0.12.0
#!RemoteAsset:  sha256:2addf372913aa9f83141bbfe67a63696e8a32325986f6e0b9dfd071c0e223bb4
Source6:        https://proxy.golang.org/github.com/hashicorp/vault/api/auth/ldap/@v/v0.12.0.zip#/module-6-v0.12.0.zip
# Module: github.com/hashicorp/vault/api/auth/userpass@v0.12.0
#!RemoteAsset:  sha256:d83cff324a9487908a9055b4fc0d35f294e6190aea4865bb4822bd85bafbef04
Source7:        https://proxy.golang.org/github.com/hashicorp/vault/api/auth/userpass/@v/v0.12.0.zip#/module-7-v0.12.0.zip
# Module: github.com/hashicorp/vault/api/auth/cert@v0.0.0-20260323152001-d43030648e0c
#!RemoteAsset:  sha256:c9e9fc17233d95c2c4ebff69eb28f290120dc502057b51cacb744b1b5445af76
Source8:        https://proxy.golang.org/github.com/hashicorp/vault/api/auth/cert/@v/v0.0.0-20260323152001-d43030648e0c.zip#/module-8-v0.0.0-20260323152001-d43030648e0c.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Use credential types exported by current cloud.google.com/go/iam.
Patch2000:      2000-use-cloud-iam-credential-types.patch

BuildRequires:  go >= 1.24.0
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(cloud.google.com/go/compute/metadata)
BuildRequires:  go(cloud.google.com/go/iam/credentials/apiv1)
BuildRequires:  go(github.com/aws/aws-sdk-go/aws/credentials)
BuildRequires:  go(github.com/aws/aws-sdk-go/aws/ec2metadata)
BuildRequires:  go(github.com/aws/aws-sdk-go/aws/session)
BuildRequires:  go(github.com/cenkalti/backoff/v4)
BuildRequires:  go(github.com/go-jose/go-jose/v4)
BuildRequires:  go(github.com/go-jose/go-jose/v4/jwt)
BuildRequires:  go(github.com/go-test/deep)
BuildRequires:  go(github.com/hashicorp/errwrap)
BuildRequires:  go(github.com/hashicorp/go-cleanhttp)
BuildRequires:  go(github.com/hashicorp/go-hclog)
BuildRequires:  go(github.com/hashicorp/go-multierror)
BuildRequires:  go(github.com/hashicorp/go-retryablehttp)
BuildRequires:  go(github.com/hashicorp/go-rootcerts)
BuildRequires:  go(github.com/hashicorp/go-secure-stdlib/awsutil)
BuildRequires:  go(github.com/hashicorp/go-secure-stdlib/parseutil)
BuildRequires:  go(github.com/hashicorp/go-secure-stdlib/strutil)
BuildRequires:  go(github.com/hashicorp/go-uuid)
BuildRequires:  go(github.com/hashicorp/hcl)
BuildRequires:  go(github.com/hashicorp/hcl/hcl/ast)
BuildRequires:  go(github.com/hashicorp/hcl/hcl/parser)
BuildRequires:  go(github.com/mitchellh/go-homedir)
BuildRequires:  go(github.com/mitchellh/mapstructure)
BuildRequires:  go(github.com/natefinch/atomic)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(golang.org/x/net/http2)
BuildRequires:  go(golang.org/x/time/rate)
BuildRequires:  go(google.golang.org/genproto/googleapis/iam/credentials/v1)

Requires:       go(cloud.google.com/go/compute/metadata)
Requires:       go(cloud.google.com/go/iam/credentials/apiv1)
Requires:       go(github.com/aws/aws-sdk-go/aws/credentials)
Requires:       go(github.com/aws/aws-sdk-go/aws/ec2metadata)
Requires:       go(github.com/aws/aws-sdk-go/aws/session)
Requires:       go(github.com/cenkalti/backoff/v4)
Requires:       go(github.com/go-jose/go-jose/v4)
Requires:       go(github.com/go-jose/go-jose/v4/jwt)
Requires:       go(github.com/hashicorp/errwrap)
Requires:       go(github.com/hashicorp/go-cleanhttp)
Requires:       go(github.com/hashicorp/go-hclog)
Requires:       go(github.com/hashicorp/go-multierror)
Requires:       go(github.com/hashicorp/go-retryablehttp)
Requires:       go(github.com/hashicorp/go-rootcerts)
Requires:       go(github.com/hashicorp/go-secure-stdlib/awsutil)
Requires:       go(github.com/hashicorp/go-secure-stdlib/parseutil)
Requires:       go(github.com/hashicorp/go-secure-stdlib/strutil)
Requires:       go(github.com/hashicorp/go-uuid)
Requires:       go(github.com/hashicorp/hcl)
Requires:       go(github.com/hashicorp/hcl/hcl/ast)
Requires:       go(github.com/hashicorp/hcl/hcl/parser)
Requires:       go(github.com/mitchellh/go-homedir)
Requires:       go(github.com/mitchellh/mapstructure)
Requires:       go(github.com/natefinch/atomic)
Requires:       go(golang.org/x/net/http2)
Requires:       go(golang.org/x/time/rate)
Requires:       go(google.golang.org/genproto/googleapis/iam/credentials/v1)

%description
This package provides the Go client API for interacting with HashiCorp Vault.

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
