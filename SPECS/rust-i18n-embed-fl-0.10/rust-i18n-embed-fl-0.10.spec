# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name i18n-embed-fl
%global full_version 0.10.1
%global pkgname i18n-embed-fl-0.10

Name:           rust-i18n-embed-fl-0.10
Version:        0.10.1
Release:        %autorelease
Summary:        Rust crate "i18n-embed-fl"
License:        MIT
URL:            https://github.com/kellpossible/cargo-i18n/tree/master/i18n-embed-fl
#!RemoteAsset:  sha256:602e6bd30c3db2749e13e38b363a3d98d9d41de1d8de7a79c31bb69e45b47cda
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(find-crate-0.6/default) >= 0.6.0
Requires:       crate(fluent-0.17/default) >= 0.17.0
Requires:       crate(fluent-syntax-0.12/default) >= 0.12.0
Requires:       crate(i18n-config-0.4/default) >= 0.4.7
Requires:       crate(i18n-embed-0.16/default) >= 0.16.0
Requires:       crate(i18n-embed-0.16/filesystem-assets) >= 0.16.0
Requires:       crate(i18n-embed-0.16/fluent-system) >= 0.16.0
Requires:       crate(proc-macro-error3-3/default) >= 3.0.0
Requires:       crate(proc-macro2-1/default) >= 1.0.0
Requires:       crate(quote-1/default) >= 1.0.0
Requires:       crate(strsim-0.11/default) >= 0.11.0
Requires:       crate(syn-2/default) >= 2.0.0
Requires:       crate(syn-2/derive) >= 2.0.0
Requires:       crate(syn-2/extra-traits) >= 2.0.0
Requires:       crate(syn-2/full) >= 2.0.0
Requires:       crate(syn-2/parsing) >= 2.0.0
Requires:       crate(syn-2/printing) >= 2.0.0
Requires:       crate(syn-2/proc-macro) >= 2.0.0
Requires:       crate(unic-langid-0.9/default) >= 0.9.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "i18n-embed-fl"

%package     -n %{name}+dashmap
Summary:        Macro to perform compile time checks when using the i18n-embed crate and the fluent localization system - feature "dashmap"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(dashmap-6/default) >= 6.0.0
Provides:       crate(%{pkgname}/dashmap) = %{version}

%description -n %{name}+dashmap
This metapackage enables feature "dashmap" for the Rust i18n-embed-fl crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
