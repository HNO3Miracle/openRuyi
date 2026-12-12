# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gojsondiff
%define go_import_path  github.com/yudai/gojsondiff

Name:           go-github-yudai-gojsondiff
Version:        1.0.0
Release:        %autorelease
Summary:        Implements "Diff" that compares two JSON objects and generates Deltas that describes differences between them
License:        MIT
URL:            https://github.com/yudai/gojsondiff
#!RemoteAsset:  sha256:0201cada9e0ed69da611ad169b4be2cc10154c2970d1166ff06ab617b981df7a
Source0:        https://github.com/yudai/gojsondiff/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go(github.com/onsi/ginkgo)
BuildRequires:  go(github.com/onsi/gomega)
BuildRequires:  go(github.com/yudai/golcs)
BuildRequires:  go(github.com/sergi/go-diff/diffmatchpatch)
BuildRequires:  go
BuildRequires:  go-rpm-macros

Requires:       go(github.com/sergi/go-diff/diffmatchpatch)
Requires:       go(github.com/yudai/golcs)

%description
See jd/main.go for how to use this library.

# The commands need CLI modules the library does not use.
%prep -a
rm -rf jd jp

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
