# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           golcs
%define go_import_path  github.com/yudai/golcs
%define commit_id       ecda9a501e8220fae3b4b600c3db4b0ba22cfc68

Name:           go-github-yudai-golcs
Version:        0+git20170316.ecda9a5
Release:        %autorelease
Summary:        Package lcs provides functions to calculate Longest Common Subsequence (LCS) values from two arbitrary arrays
License:        MIT
URL:            https://github.com/yudai/golcs
#!RemoteAsset:  sha256:44084a8bf6b7d0a73ad17498c47a118ab5cc587b8dac86d4d74166379a840d36
Source0:        https://github.com/yudai/golcs/archive/ecda9a501e82.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# TestContextCancel allocates a huge table and runs out of memory on riscv64 builders.
BuildOption(check):  -skip '^TestContextCancel$'
BuildOption(prep):  -n %{_name}-%{commit_id}

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
A package to calculate LCS
(http://en.wikipedia.org/wiki/Longest_common_subsequence_problem) of
slices.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
