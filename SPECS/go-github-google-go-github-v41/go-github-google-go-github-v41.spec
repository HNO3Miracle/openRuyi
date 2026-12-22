# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-github
%define go_import_path  github.com/google/go-github/v41

Name:           go-github-google-go-github-v41
Version:        41.0.0
Release:        %autorelease
Summary:        Go client library for the GitHub API
License:        BSD-3-Clause
URL:            https://github.com/google/go-github
#!RemoteAsset:  sha256:c35a57479fc3174ffc52a81d181d0907856747008648e776701825082ab439e9
Source0:        https://github.com/google/go-github/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# https://github.com/google/go-github/pull/4029
Patch1000:      1000-feat-Ensure-compatibility-with-encoding-json-v2-experiment.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/go-querystring)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(google.golang.org/appengine)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/google/go-querystring)
Requires:       go(golang.org/x/crypto)

%description
Go-github provides a Go client library for accessing the GitHub REST API.

%prep -a
# Separate Go modules with their own versions; they are not packaged here.
rm -rf example/newreposecretwithlibsodium example/newreposecretwithxcrypto scrape update-urls

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
