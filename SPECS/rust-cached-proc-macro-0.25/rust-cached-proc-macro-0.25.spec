# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name cached_proc_macro
%global full_version 0.25.0
%global pkgname cached-proc-macro-0.25

Name:           rust-cached-proc-macro-0.25
Version:        0.25.0
Release:        %autorelease
Summary:        Rust crate "cached_proc_macro"
License:        MIT
URL:            https://github.com/jaemk/cached
#!RemoteAsset:  sha256:9225bdcf4e4a9a4c08bf16607908eb2fbf746828d5e0b5e019726dbf6571f201
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(darling-0.20/default) >= 0.20.8
Requires:       crate(proc-macro2-1/default) >= 1.0.49
Requires:       crate(quote-1/default) >= 1.0.6
Requires:       crate(syn-2/default) >= 2.0.52

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "cached_proc_macro"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
